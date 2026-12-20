.syntax unified
.arm
.section .entry,"ax"
.globl _start
_start:
    push {r4,fp,ip,lr}
    b main
.section .main,"ax"
@ sb per-film table 0x1224758, sl menu state 0x11802c0
@ v26: tail lr restore (non-Fuji/ACROS/MONO freeze), session record by
@ highlight key post-handler, guard only on root/0 node, cleanup no
@ contrast read, right unconditional apply, sync apply-only (no record
@ old, setter only if contrast != target), init full clear + sweep,
@ snapshot skipped while in fx_node (kind9 slot pollution guard).
main:
    push {r1,r2,r3,r5,r8,sb,sl,lr}
    mov r4,r0
    ldr sb,=0x1224758
    ldr sl,=0x11802c0
    ldrb r0,[sb,#32]
    cmp r0,#0x5a
    beq init_done
    ldr r0,=0x005affff
    str r0,[sb,#30]
init_done:
    ldrb r0,[sb,#33]
    cmp r0,#0
    bne call_handler
    cmp r4,#0x1b
    beq call_handler
    ldr r0,=0x119299b
    ldrb r8,[r0]
    ldrb ip,[r0,#11]
    mov r0,r8
    bl fuji_check
    moveq r1,#0
    ldrbne r1,[sb,r8]
    cmp ip,r1
    beq call_handler
    mov r0,r1
    bl set_fx
call_handler:
    mov r0,r4
    ldm sp,{r1,r2,r3}
    bl handler
    mov r8,r0
    ldr r0,[sl]
    ldr r1,=fx_node
    cmp r0,r1
    beq in_fx
    ldrb r0,[sb,#33]
    cmp r0,#0
    beq snapshot_it
    ldr r0,[sl]
    ldr r1,=0xeea334
    cmp r0,r1
    bne snapshot_it
do_cleanup:
    bl cleanup
    b snapshot_it
in_fx:
    ldrb r1,[sb,#29]
    bl record_highlight
    b done
snapshot_it:
    ldr r0,[sl]
    ldr r0,[r0]
    and r0,r0,#0xff
    bl snapshot
done:
    mov r0,r8
    pop {r1,r2,r3,r5,r8,sb,sl,lr}
    pop {r4,fp,ip,pc}
record_highlight:
    ldr r0,[sl,#8]
    cmp r0,#3
    bxhs lr
    ldr r2,=0x1aa9f08
    ldr r0,[r2,r0,lsl #3]
    cmp r0,#1
    moveq r0,#4
    subne r0,r0,#2
    lslne r0,r0,#1
    strb r0,[sb,r1]
    bx lr
cleanup:
    push {lr}
    bl sweep_rows
    strb r0,[sb,#33]
    ldr r0,[sb,#36]
    str r0,[sl,#0x43c]
    pop {pc}
sweep_rows:
    ldr r1,=0x3e0280
    ldr r2,=fx_node
    mov r0,#20
sweep_loop:
    ldr r3,[r1,#4]
    cmp r3,r2
    moveq r3,#0
    streq r3,[r1,#4]
    add r1,r1,#8
    subs r0,r0,#1
    bne sweep_loop
    bx lr
norm_fx:
    cmp r0,#2
    cmpne r0,#4
    movne r0,#0
    bx lr
set_fx:
    cmp r0,#2
    cmpne r0,#4
    movne r0,#0
    mov r1,r0
    movw r0,#529
    mov r2,#0
    b setter_api
fuji_check:
    ldr r2,=0x00fc380b
    mov r3,#1
    mov r3,r3,lsl r0
    ands r0,r3,r2
    bx lr
.globl right48,right55
right55:
    push {r0,r1,r2,r3,r4,r5,r6,r7,sb,sl,ip,lr}
    ldr r4,=0x146ff28
    b right_common
right48:
    push {r0,r1,r2,r3,r4,r5,r6,r7,sb,sl,ip,lr}
    ldr r4,=0x146e77c
right_common:
    ldr sb,=0x1224758
    ldr sl,=0x11802c0
    ldr r0,[sl]
    ldr r1,=0xeea334
    cmp r0,r1
    bne tail
    ldrb r0,[sl,#0x860]
    cmp r0,#1
    bne tail
    ldr r5,[sl,#8]
    cmp r5,#20
    bhs tail
    ldr r6,=0x3e0280
    add r6,r6,r5,lsl #3
    ldr r0,[r6]
    ldr r1,=0x3e1450
    add r1,r1,r0,lsl #4
    ldr r7,[r1,#8]
    mov r0,r7
    bl fuji_check
    beq tail
    bl sweep_rows
    ldrb r0,[sb,#33]
    cmp r0,#0
    blne cleanup
    ldrb r0,[sb,r7]
    bl set_fx
    strb r7,[sb,#29]
    ldrb r0,[sb,r7]
    bl norm_fx
    mov r1,#0x1e
    mov r1,r1,lsr r0
    and r1,r1,#3
    ldr r0,[sl,#0x43c]
    str r0,[sb,#36]
    str r1,[sl,#0x43c]
    ldr r0,=fx_node
    str r0,[r6,#4]
    strb r1,[sb,#33]
    mov r0,#0x16
    mov r1,#0x25
    bl post_event
    bl process_event
    pop {r0,r1,r2,r3,r4,r5,r6,r7,sb,sl,ip,pc}
tail:
    ldr lr,[sp,#44]
    str r4,[sp,#44]
    pop {r0,r1,r2,r3,r4,r5,r6,r7,sb,sl,ip,pc}
.ltorg
.section .node,"a"
.balign 4
.globl fx_node
fx_node:
    .word 0x02110209
    .word 11
    .word 0
    .word 0xeea334
    .word 0x1aa9f08
    .word 0x1aa9f28
    .word 9
