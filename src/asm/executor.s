@ Low-RAM differential executor, loaded at 0x24200 in the mini ffboot.
@ Stage-A entry (loader hook 0x69c) applies seg0 group 0 and installs
@ three seg0 hooks; B1/B2/B3 entries apply the seg1 / GVFF-LX32 /
@ resource groups as those segments finish loading, then commit groups
@ publish LX32 pointers only after their prerequisite groups landed.
@ Every group is FNV-1a checksummed and anchor-checked; on any failure
@ the executor leaves the stock path untouched.
@ Assembled by build.py with clang --target=armv7a-none-eabi + ld.lld.
    .syntax unified
    .arm
    .equ CODE_VA, 0x24200
    .equ STATE_VA, 0x24c00
    .equ TABLE_VA, 0x24d00
    .equ TABLE_MAGIC, 0x46325458
    .equ STATE_MAGIC, 0x53525458
    .equ END_MAGIC, 0x45425458
    .equ HEADER_LEN, 64
    .equ DESC_LEN, 48
    .equ GROUP_COUNT, 8
    .equ PAYLOAD_OFF, 448
    .equ FFBOOT_LEN, 0x31000
    .equ HOOK_B1, 0xcf7514
    .equ HOOK_B2, 0xcf757c
    .equ HOOK_B3, 0xcf75bc
    .equ HOOK_WORD, 0xe1a09000
    .equ CACHE_LOADER, 0x1f7c
    .equ CACHE_SEG0, 0xcf20d0

    .section .text, "ax"
    .globl stage_a_entry
    .globl b1_entry
    .globl b2_entry
    .globl b3_entry

stage_a_entry:
    push {r0-r5, ip, lr}
    mrs ip, apsr
    push {ip, lr}
    sub sp, sp, #16
    mov r3, #0
    str r3, [sp, #0]
    str r0, [sp, #4]
    b common
    .balign 32
b1_entry:
    push {r0-r5, ip, lr}
    mrs ip, apsr
    push {ip, lr}
    sub sp, sp, #16
    mov r3, #1
    str r3, [sp, #0]
    str r0, [sp, #4]
    b common
    .balign 32
b2_entry:
    push {r0-r5, ip, lr}
    mrs ip, apsr
    push {ip, lr}
    sub sp, sp, #16
    mov r3, #2
    str r3, [sp, #0]
    str r0, [sp, #4]
    b common
    .balign 32
b3_entry:
    push {r0-r5, ip, lr}
    mrs ip, apsr
    push {ip, lr}
    sub sp, sp, #16
    mov r3, #3
    str r3, [sp, #0]
    str r0, [sp, #4]
    b common

common:
    push {r6-r8, sl, fp, lr}
    ldr r4, [sp, #24]          @ event
    ldr r5, [sp, #28]          @ original status r0
    mov r6, #0                 @ any_applied
    ldr r7, =STATE_VA
    ldr r8, =TABLE_VA
    cmp r4, #0
    beq event_stage_a
    @ B events: state must have been initialised by Stage-A.
    ldr r0, [r7, #0]
    ldr r1, =STATE_MAGIC
    cmp r0, r1
    bne common_return
    bl verify_table
    cmp r0, #0
    bne b_error
    bl record_event
    cmp r5, #0
    bne b_error
    mov r0, #1
    lsl r0, r0, r4
    ldr r1, [r7, #4]
    orr r1, r1, r0
    str r1, [r7, #4]           @ done_mask
    cmp r4, #1
    moveq r0, #1
    cmp r4, #2
    moveq r0, #2
    cmp r4, #3
    moveq r0, #5
    bl apply_group
    cmp r0, #0
    bne b_error
    mov r6, #1
    bl try_commits
    cmp r0, #0
    movne r6, #1
    cmp r6, #0
    beq common_return
    bl cache_seg0
    b common_return
b_error:
    mov r0, #1
    lsl r0, r0, r4
    ldr r1, [r7, #12]
    orr r1, r1, r0
    str r1, [r7, #12]          @ error_mask (event bits)
    b common_return

event_stage_a:
    bl verify_table
    cmp r0, #0
    bne common_return
    mov sl, #0
3:  mov r0, sl
    mov r1, #0
    bl verify_group
    cmp r0, #0
    bne common_return
    add sl, sl, #1
    cmp sl, #GROUP_COUNT
    blo 3b
    @ B hook sites must still hold the original instruction.
    ldr r0, =HOOK_B1
    ldr r0, [r0]
    ldr r1, =HOOK_WORD
    cmp r0, r1
    bne common_return
    ldr r0, =HOOK_B2
    ldr r0, [r0]
    cmp r0, r1
    bne common_return
    ldr r0, =HOOK_B3
    ldr r0, [r0]
    cmp r0, r1
    bne common_return
    @ Initialise state.
    ldr r0, =STATE_MAGIC
    str r0, [r7, #0]
    mov r0, #0
    str r0, [r7, #4]
    str r0, [r7, #8]
    str r0, [r7, #12]
    ldr r0, [r8, #20]
    str r0, [r7, #16]          @ chain = header checksum
    str r0, [r7, #52]
    mov r0, #0
    str r0, [r7, #20]
    str r0, [r7, #24]
    str r0, [r7, #28]
    str r0, [r7, #32]
    str r0, [r7, #36]
    str r0, [r7, #40]
    str r0, [r7, #44]
    str r0, [r7, #48]
    ldr r0, =END_MAGIC
    str r0, [r7, #60]
    bl record_event
    cmp r5, #0
    bne b_error
    mov r0, #0
    bl apply_group
    cmp r0, #0
    bne b_error
    @ Install B hooks (BL to low-RAM entries).
    ldr r0, =HOOK_B1
    ldr r1, =0xebccb341  @ bl 0x24220 from hook 0xcf7514
    str r1, [r0]
    ldr r0, =HOOK_B2
    ldr r1, =0xebccb32f  @ bl 0x24240 from hook 0xcf757c
    str r1, [r0]
    ldr r0, =HOOK_B3
    ldr r1, =0xebccb327  @ bl 0x24260 from hook 0xcf75bc
    str r1, [r0]
    ldr r0, [r7, #4]
    orr r0, r0, #1
    str r0, [r7, #4]
    bl cache_loader
    b common_return

common_return:
    pop {r6-r8, sl, fp, lr}
    ldr r3, [sp, #0]           @ event
    ldr r0, [sp, #4]           @ original status
    add sp, sp, #16
    cmp r3, #0
    moveq r6, r0               @ replay loader hook: mov r6, r0
    movne sb, r0               @ replay seg0 hooks: mov sb, r0
    pop {ip, lr}
    msr apsr_nzcvq, ip
    pop {r0-r5, ip, lr}
    bx lr

record_event:
    @ r4=event, r5=status, r7=state; preserves r4-r8
    add r0, r7, #20
    ldr r1, [r0, r4, lsl #2]
    add r1, r1, #1
    str r1, [r0, r4, lsl #2]
    add r0, r7, #36
    str r5, [r0, r4, lsl #2]
    bx lr

cache_loader:
    push {r4, lr}
    movw r3, #0x1f7c
    movt r3, #0
    blx r3
    mov r0, #0
    mcr p15, 0, r0, c7, c5, 0  @ ICIALLU
    dsb sy
    isb sy
    pop {r4, pc}

cache_seg0:
    push {r4, lr}
    movw r3, #0x20d0
    movt r3, #0xcf
    blx r3
    mov r0, #0
    mcr p15, 0, r0, c7, c1, 0  @ ICIALLUIS
    dsb sy
    isb sy
    pop {r4, pc}

@ fnv_update: r0=ptr r1=len r2=hash -> r0=hash; clobbers r0-r3,ip
fnv_update:
    cmp r1, #0
    moveq r0, r2
    bxeq lr
    ldr r3, =0x01000193
1:  ldrb ip, [r0], #1
    eor r2, r2, ip
    mul r2, r3, r2
    subs r1, r1, #1
    bne 1b
    mov r0, r2
    bx lr

@ verify_table -> r0=0 ok.  Preserves r4-r8,sl,fp.
verify_table:
    push {r4-r8, sl, fp, lr}
    ldr r4, =TABLE_VA
    ldr r0, [r4, #0]
    ldr r1, =TABLE_MAGIC
    cmp r0, r1
    bne vt_fail
    ldr r0, [r4, #4]
    cmp r0, #1
    bne vt_fail
    ldr r0, [r4, #8]
    cmp r0, #HEADER_LEN
    bne vt_fail
    ldr r0, [r4, #12]
    cmp r0, #GROUP_COUNT
    bne vt_fail
    ldr r5, [r4, #16]          @ table_len
    cmp r5, #PAYLOAD_OFF
    blo vt_fail
    ldr r0, =TABLE_VA
    add r0, r0, r5
    ldr r1, =FFBOOT_LEN
    cmp r0, r1
    bhi vt_fail
    ldr r0, [r4, #40]
    ldr r1, =FFBOOT_LEN
    cmp r0, r1
    bne vt_fail
    ldr r0, [r4, #44]
    cmp r0, #DESC_LEN
    bne vt_fail
    sub r0, r5, #4
    ldr r0, [r4, r0]
    ldr r1, =END_MAGIC
    eor r1, r1, r5
    cmp r0, r1
    bne vt_fail
    @ header checksum: FNV over header+descriptors, checksum field as zero
    mov r0, r4
    mov r1, #20
    ldr r2, =0x811c9dc5
    bl fnv_update
    mov r2, r0
    mov r1, #4
    ldr r3, =0x01000193
    mov ip, #0
1:  eor r2, r2, ip
    mul r2, r3, r2
    subs r1, r1, #1
    bne 1b
    add r0, r4, #24
    mov r1, #(PAYLOAD_OFF - 24)
    bl fnv_update
    ldr r1, [r4, #20]
    cmp r0, r1
    bne vt_fail
    @ payload checksum over payload + end sentinel
    add r0, r4, #PAYLOAD_OFF
    sub r1, r5, #PAYLOAD_OFF
    ldr r2, =0x811c9dc5
    bl fnv_update
    ldr r1, [r4, #24]
    cmp r0, r1
    bne vt_fail
    mov r0, #0
    pop {r4-r8, sl, fp, pc}
vt_fail:
    mov r0, #1
    pop {r4-r8, sl, fp, pc}

@ verify_group: r0=id r1=check_anchors -> r0=0 ok. Preserves r4-r8,sl,fp.
verify_group:
    push {r4-r8, sl, fp, lr}
    mov r4, r0                 @ id
    mov r5, r1                 @ anchor flag
    cmp r4, #GROUP_COUNT
    bhs vg_fail
    ldr r6, =TABLE_VA
    add r7, r6, #HEADER_LEN
    add r7, r7, r4, lsl #5
    add r7, r7, r4, lsl #4     @ desc = table+64+id*48
    ldr r0, [r7, #0]
    cmp r0, r4
    bne vg_fail
    ldr r8, [r6, #16]          @ table_len
    ldr r0, [r7, #8]           @ payload offset
    cmp r0, #PAYLOAD_OFF
    blo vg_fail
    ldr r1, [r7, #12]          @ payload len
    cmp r1, #8
    blo vg_fail
    add r2, r0, r1
    cmp r2, r8
    bhi vg_fail
    add r0, r6, r0
    ldr r2, =0x811c9dc5
    bl fnv_update
    ldr r1, [r7, #20]
    cmp r0, r1
    bne vg_fail
    cmp r5, #0
    beq vg_hunks
    ldr r0, [r7, #24]
    ldr r0, [r0]
    ldr r1, [r7, #28]
    cmp r0, r1
    bne vg_fail
    ldr r0, [r7, #32]
    ldr r0, [r0]
    ldr r1, [r7, #36]
    cmp r0, r1
    bne vg_fail
vg_hunks:
    ldr r0, [r7, #8]
    add sl, r6, r0             @ payload ptr
    ldr r1, [r7, #12]
    add fp, sl, r1             @ payload end
    mov r4, #0                 @ hunk count seen
vg_loop:
    add r0, sl, #8
    cmp r0, fp
    bhi vg_fail
    ldr r0, [sl, #0]           @ dst
    ldr r1, [sl, #4]           @ len
    cmp r0, #0
    beq vg_term
    cmp r1, #0
    beq vg_fail
    ldr r2, =0x10000
    cmp r1, r2
    bhi vg_fail
    ldr r2, [r7, #40]          @ segment min
    cmp r0, r2
    blo vg_fail
    add r2, r0, r1
    cmp r2, r0
    blo vg_fail
    ldr r3, [r7, #44]          @ segment max
    cmp r2, r3
    bhi vg_fail
    @ exclusion zones + hook sites: fail on overlap
    ldr r3, =0xce4358
    cmp r2, r3
    bls vg_ex2
    ldr r3, =0xce435c
    cmp r0, r3
    blo vg_fail
vg_ex2:
    ldr r3, =0xce5050
    cmp r2, r3
    bls vg_ex3
    ldr r3, =0xce50a0
    cmp r0, r3
    blo vg_fail
vg_ex3:
    ldr r3, =0xce51ac
    cmp r2, r3
    bls vg_ex4
    ldr r3, =0xce51b0
    cmp r0, r3
    blo vg_fail
vg_ex4:
    ldr r3, =HOOK_B1
    cmp r2, r3
    bls vg_ex5
    add r3, r3, #4
    cmp r0, r3
    blo vg_fail
vg_ex5:
    ldr r3, =HOOK_B2
    cmp r2, r3
    bls vg_ex6
    add r3, r3, #4
    cmp r0, r3
    blo vg_fail
vg_ex6:
    ldr r3, =HOOK_B3
    cmp r2, r3
    bls vg_next
    add r3, r3, #4
    cmp r0, r3
    blo vg_fail
vg_next:
    add r1, r1, #3
    bic r1, r1, #3
    add sl, sl, #8
    add sl, sl, r1
    cmp sl, fp
    bhi vg_fail
    add r4, r4, #1
    b vg_loop
vg_term:
    cmp r1, #0
    bne vg_fail
    add sl, sl, #8
    cmp sl, fp
    bne vg_fail
    ldr r0, [r7, #16]
    cmp r0, r4
    bne vg_fail
    mov r0, #0
    pop {r4-r8, sl, fp, pc}
vg_fail:
    mov r0, #1
    pop {r4-r8, sl, fp, pc}

@ apply_group: r0=id -> r0=0 ok (incl. already applied). Preserves r4-r8,sl,fp.
apply_group:
    push {r4-r8, sl, fp, lr}
    mov r4, r0
    ldr r7, =STATE_VA
    mov r0, #1
    lsl r0, r0, r4
    ldr r1, [r7, #8]
    tst r1, r0
    movne r0, #0
    popne {r4-r8, sl, fp, pc}
    ldr r6, =TABLE_VA
    add r5, r6, #HEADER_LEN
    add r5, r5, r4, lsl #5
    add r5, r5, r4, lsl #4     @ desc
    ldr r0, [r5, #4]           @ prereq mask
    ldr r1, [r7, #8]
    and r1, r1, r0
    cmp r1, r0
    bne ag_fail
    mov r0, r4
    mov r1, #1
    bl verify_group
    cmp r0, #0
    bne ag_fail
    ldr r0, [r5, #8]
    add sl, r6, r0             @ payload ptr
ag_loop:
    ldr r0, [sl, #0]
    cmp r0, #0
    beq ag_done
    ldr r1, [sl, #4]
    add r2, sl, #8
1:  ldrb r3, [r2], #1
    strb r3, [r0], #1
    subs r1, r1, #1
    bne 1b
    ldr r1, [sl, #4]
    add r1, r1, #3
    bic r1, r1, #3
    add sl, sl, #8
    add sl, sl, r1
    b ag_loop
ag_done:
    mov r0, #1
    lsl r0, r0, r4
    ldr r1, [r7, #8]
    orr r1, r1, r0
    str r1, [r7, #8]
    ldr r0, [r7, #16]
    ror r0, r0, #27
    eor r0, r0, r4
    ldr r1, [r5, #20]
    eor r0, r0, r1
    str r0, [r7, #16]
    mov r0, #0
    pop {r4-r8, sl, fp, pc}
ag_fail:
    mov r0, #1
    lsl r0, r0, r4
    ldr r1, [r7, #12]
    orr r1, r1, r0
    str r1, [r7, #12]
    mov r0, #1
    pop {r4-r8, sl, fp, pc}

@ try_commits -> r0=1 if any commit group applied now. Preserves r4-r8,sl,fp.
try_commits:
    push {r4-r8, sl, fp, lr}
    mov r4, #0                 @ any
    mov r5, #3
    bl tc_one
    mov r5, #4
    bl tc_one
    mov r5, #6
    bl tc_one
    mov r5, #7
    bl tc_one
    mov r0, r4
    pop {r4-r8, sl, fp, pc}
tc_one:
    push {r6, lr}
    ldr r7, =STATE_VA
    mov r0, #1
    lsl r0, r0, r5
    ldr r1, [r7, #8]
    tst r1, r0
    popne {r6, pc}
    ldr r6, =TABLE_VA
    add r0, r6, #HEADER_LEN
    add r0, r0, r5, lsl #5
    add r0, r0, r5, lsl #4
    ldr r0, [r0, #4]
    and r1, r1, r0
    cmp r1, r0
    popne {r6, pc}
    mov r0, r5
    bl apply_group
    cmp r0, #0
    moveq r4, #1
    pop {r6, pc}

    .ltorg
