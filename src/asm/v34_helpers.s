
.syntax unified
.arm
.section .helpers,"ax"
@ sb table 0x1224758: [0..31] per-MODE FX, +32 magic 0x5a, +33 session
@ flag, +34 session MODE, +35 CCE bkup {0,2,4}, +36 lastkey word.
.globl pre_helper
@ in: r0=event r1=arg, sb/sl set by main. out r0=1 skip sync, 0 do sync.
pre_helper:
    push {r4,r5,lr}
    mov r4,r0
    mov r5,r1
    ldrb r0,[sb,#33]
    cmp r0,#0
    beq pre_nosession
    cmp r4,#0x1b
    beq pre_skip
    ldr r0,[sl]
    ldr r1,=0x190bb80
    cmp r0,r1
    beq pre_skip
    cmp r4,#0x16
    bne pre_cleanup
    ldr r1,=0xeea334
    cmp r0,r1
    bne pre_cleanup
    ldr r1,[sl,#8]
    cmp r1,#23
    bhs pre_cleanup
    ldr r2,[r0,#16]
    add r1,r2,r1,lsl #3
    ldr r1,[r1,#4]
    ldr r2,=0x190bb80
    cmp r1,r2
    beq pre_skip
pre_cleanup:
    bl cleanup_fn
    mov r0,#0
    pop {r4,r5,pc}
pre_nosession:
    cmp r4,#0x1b
    moveq r0,#1
    movne r0,#0
    pop {r4,r5,pc}
pre_skip:
    mov r0,#1
    pop {r4,r5,pc}
.globl post_helper
@ in: r0=node after handler, sb/sl set by main. out r0=1 snapshot, 0 done.
post_helper:
    push {r4,r5,r6,lr}
    mov r4,r0
    ldr r1,=0x190bb80
    cmp r4,r1
    bne post_notfx
    ldrb r1,[sb,#34]
    bl record_fn
    mov r0,#0
    pop {r4,r5,r6,pc}
post_notfx:
    ldr r1,=0x1aa9eec
    cmp r4,r1
    bne post_not_iqfx
    ldr r0,=0x119299b
    ldrb r5,[r0]
    ldrb r6,[r0,#11]
    mov r0,r5
    bl fuji_fn
    beq post_snap
    @ r6 is contrast bkup 0x11929a6, domain {0,2,4} = per-film table
    @ domain. Identity-sanitize only; v31 subs/movhi/movlo rotated it.
    cmp r6,#2
    cmpne r6,#4
    movne r6,#0
    strb r6,[sb,r5]
    b post_snap
post_not_iqfx:
    ldrb r0,[sb,#33]
    cmp r0,#0
    beq post_snap
    ldr r1,=0xeea334
    cmp r4,r1
    bne post_snap
    bl cleanup_fn
post_snap:
    mov r0,#1
    pop {r4,r5,r6,pc}
.globl menu_init_wrapper
@ Hook at menu_init entry 0xb51da0. Restore sb slot only for the GUI-init
@ caller (lr=0x1531f5c) when magic present; boot/reset callers clear.
menu_init_wrapper:
    push {r0,r1,r2,r3,lr}
    sub sp,sp,#44
    mov r0,#0
    str r0,[sp,#40]
    ldr r0,[sp,#60]
    ldr r1,=0x1531f5c
    cmp r0,r1
    bne mi_call
mi_gui:
    ldr r2,=0x1224758
    ldrb r0,[r2,#32]
    cmp r0,#0x5a
    bne mi_call
    mov r0,#1
    str r0,[sp,#40]
    mov r1,sp
    mov r3,#10
mi_save:
    ldr r0,[r2],#4
    str r0,[r1],#4
    subs r3,r3,#1
    bne mi_save
mi_call:
    ldr r0,[sp,#44]
    ldr r1,[sp,#48]
    ldr r2,[sp,#52]
    ldr r3,[sp,#56]
    bl menu_init_orig
    ldr r1,[sp,#40]
    cmp r1,#0
    beq mi_done
    str r0,[sp,#40]
    ldr r2,=0x1224758
    mov r1,sp
    mov r3,#10
mi_restore:
    ldr r0,[r1],#4
    str r0,[r2],#4
    subs r3,r3,#1
    bne mi_restore
    ldr r0,[sp,#40]
mi_done:
    ldr lr,[sp,#60]
    add sp,sp,#64
    bx lr
menu_init_orig:
    push {r4,r5,r6,r7,r8,sb,fp,lr}
    b menu_init_body
.globl get_wrapper
@ Hook menu get wrapper 0xb510b8: SETP530 from RAM byte, else stock.
get_wrapper:
    push {ip,lr}
    movw ip,#530
    cmp r0,ip
    bne get_orig
    cmp r1,#0
    movne r0,#0
    popne {ip,pc}
    ldr ip,=0x1224758
    ldrb r0,[ip,#35]
    cmp r0,#2
    cmpne r0,#4
    movne r0,#0
    pop {ip,pc}
get_orig:
    pop {ip,lr}
    push {fp,lr}
    b get_body
.globl set_wrapper
@ Hook menu set wrapper 0xb51098: SETP530 to RAM byte, else stock.
set_wrapper:
    push {ip,lr}
    movw ip,#530
    cmp r0,ip
    bne set_orig
    cmp r2,#0
    bne set_ret
    cmp r1,#2
    cmpne r1,#4
    movne r1,#0
    ldr ip,=0x1224758
    strb r1,[ip,#35]
set_ret:
    mov r0,#1
    pop {ip,pc}
set_orig:
    pop {ip,lr}
    push {fp,lr}
    b set_body
.globl cce_entry
@ Matrix stub tail: FX stub first (r3/r5/fp as stock), then CCE delta
@ added to the 9 int64 matrix entries at fp-0x6c.
cce_entry:
    push {r6,r7,lr}
    bl fx_stub
    ldrb r0,[r5,#0x46]
    sub r0,r0,#0x17
    cmp r0,#1
    bls cce_done
    ldrb r0,[r5,#0x44]
    cmp r0,#2
    beq cce_done
    ldrb r0,[r5,#0x144]
    cmp r0,#1
    beq cce_done
    ldrb r1,[r5,#0x91]
    cmp r1,#7
    bhs cce_done
    ldrb r0,[r5,#0x52]
    cmp r0,#2
    beq cce_done
    cmp r0,#3
    beq cce_done
    cmp r0,#10
    bhs cce_done
    mov r2,#0
    cmp r0,#7
    cmpne r0,#8
    moveq r2,#1
    ldr r3,=0x122477b
    ldrb r3,[r3]
    cmp r3,#2
    cmpne r3,#4
    bne cce_done
    ldr r0,=cce_weak
    cmp r3,#4
    addeq r0,r0,#18
    sub r1,fp,#0x6c
    mov r3,#9
cce_loop:
    ldrsh ip,[r0],#2
    asr ip,ip,r2
    ldrd r6,r7,[r1]
    adds r6,r6,ip
    adc r7,r7,ip,asr #31
    strd r6,r7,[r1],#8
    subs r3,r3,#1
    bne cce_loop
cce_done:
    pop {r6,r7,pc}
.balign 4
cce_weak:
    .hword 48,-32,-16,-20,40,-20,-16,-24,40
cce_strong:
    .hword 91,-61,-30,-38,76,-38,-30,-46,76
.ltorg
