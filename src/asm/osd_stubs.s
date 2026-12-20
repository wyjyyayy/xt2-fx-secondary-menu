
.syntax unified
.arm
.section .shared,"ax"
.globl osd_shared
osd_shared:
    push {r4,r5,r8,sb,ip,lr}
    mov r8,ip
    mov sb,r0
    and r1,r0,#0xff
    sub r1,fp,r1
    ldrd r4,r5,[r1]
    cmp r5,#0
    bne done0
    cmp sl,#0
    beq done0
    cmp r4,#19
    beq stock25
    cmp r4,#35
    bhs done0
    ldr r1,=ol_table
    add r1,r1,r4,lsl #1
    ldrh r1,[r1]
    cmp r1,#0
    beq done0
    add r2,r8,#1008
    orr r1,r1,#0xff000000
    str r1,[r2,#4]
    mov ip,#2
    b draw
stock25:
    add r2,r8,#2048
    add r2,r2,#52
    mov ip,#1
draw:
    tst sb,#0x100
    strheq r6,[r2,#0x14]
    strheq r7,[r2,#0x16]
    strhne r7,[r2,#0x14]
    strhne r6,[r2,#0x16]
    tst sb,#0x200
    beq notweak
    ldrh r1,[r2,#0x18]
    rsb r1,r1,#0xff000000
    add r1,r1,#0xff0000
    add r1,r1,#0xff00
    add r1,r1,#0xfe
    strh r1,[r2,#0x10]
notweak:
    mov r0,r2
    bl draw_func
    cmp ip,#2
    bne done_stock
    add r2,r8,#1008
    movw r1,#0x2c9
    movt r1,#0xff00
    str r1,[r2,#4]
    mov sl,#0
    b done
done_stock:
    mov sl,#1
    b done
done0:
    mov sl,#0
done:
    pop {r4,r5,r8,sb,ip,pc}
    .ltorg
.section .tramp,"ax"


.globl tramp0
tramp0:
    movw ip,#58624
    movt ip,#648
    mov r0,#332
    bl osd_shared
    b exit0


.globl tramp1
tramp1:
    movw ip,#61396
    movt ip,#648
    mov r0,#332
    bl osd_shared
    b exit1


.globl tramp2
tramp2:
    movw ip,#6956
    movt ip,#659
    mov r0,#100
    bl osd_shared
    b exit2


.globl tramp3
tramp3:
    movw ip,#9896
    movt ip,#659
    mov r0,#100
    bl osd_shared
    b exit3


.globl tramp4
tramp4:
    movw ip,#12836
    movt ip,#659
    mov r0,#108
    bl osd_shared
    b exit4


.globl tramp5
tramp5:
    movw ip,#16028
    movt ip,#659
    mov r0,#612
    bl osd_shared
    b exit5

.globl ol_table
ol_table:
    .hword 0,0,2876,0,2860,0,2856,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2852,2864,2868,2872,2880,2884,2888,2892,2896,2900,2904