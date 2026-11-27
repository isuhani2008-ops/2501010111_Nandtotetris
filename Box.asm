
// Personal Box: K = 11
// 64 pixels wide, 20 rows tall

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE

    @color
    M=0
    @DRAW
    0;JMP

(BLACK)
    @color
    M=-1

(DRAW)
    @16736
    D=A
    @ptr
    M=D

    @20
    D=A
    @rows
    M=D

(ROW)
    @4
    D=A
    @cols
    M=D

(COL)
    @color
    D=M
    @ptr
    A=M
    M=D

    @ptr
    M=M+1

    @cols
    M=M-1
    D=M
    @COL
    D;JGT

    @ptr
    D=M
    @28
    D=D+A
    @ptr
    M=D

    @rows
    M=M-1
    D=M
    @ROW
    D;JGT

    @LOOP
    0;JMP

