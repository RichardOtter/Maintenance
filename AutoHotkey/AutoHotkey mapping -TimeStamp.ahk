; ===========================================DIV50==
; NOT App / Window specific

^!r::Reload()  ; Ctrl+Alt+R to reload


; Kill hardware CapsLock completely
;*CapsLock::Return

; Use capslock for mute
CapsLock::Send "{Volume_Mute}"

; Long‑press Scroll Lock to toggle CapsLock
; but the time delay does not work
ScrollLock::
{
    if KeyWait("ScrollLock", "T0.5") {
        SetCapsLockState(!GetKeyState("CapsLock", "T"))
    }
}

; Remap Pause-Break key to sleep
Pause::DllCall("PowrProf.dll\SetSuspendState", "int", 1, "int", 0, "int", 0)


;^!v:: {   ; Ctrl+Alt+V
;    KeyWait("Ctrl")
;    KeyWait("Alt")
;    Sleep(80)
;    ;SetKeyDelay(40, 50)
;    SetKeyDelay(25, 30)
;    SendEvent("FSPID=" . A_Clipboard)
;    SendEvent("{Enter}")
;}



; ===========================================DIV50==
; RootsMagic Edit Person (all sub panels)
#HotIf WinActive("Edit Person")
; Time stamp
^!t:: {
        ToolTip "Ctrl-Alt-T chord pressed!"
        Click  ; Click current mouse position
        SendText (FormatTime("", "dd MMM yyyy"))
        SetTimer(() => ToolTip(), -700)  ; Auto-clear after 500ms
}

; always use plain text paste
^v::+^v

; ===========================================DIV50==
; RootsMagic: Add Source.
#HotIf WinActive("Add Source")
^!t:: SendText (FormatTime("", "dd MMM yyyy"))

; ===========================================DIV50==
; RootsMagic Export GEDCOM save dialog. 
#HotIf WinActive("Export GEDCOM File")
^!t:: SendText (FormatTime("", "'Otter-Saito ('yyyy-MM-dd-HHmm').ged'"))

; ===========================================DIV50==
; ALL RootsMagic
#HotIf WinGetProcessName("A") = "RootsMagic.exe"

; Press Ctrl+Alt+T to insert a timestamp
^!t::{
    Sleep 80   ; 50–100 ms is the sweet spot
    SendEvent (FormatTime("", "'_UPDATE-'yyyy-MM-dd-HHmm"))
}

; Make the Alt+Y confirmation key more accessible
F4::!y

; F6::SendText "römisch-katholisch"
; F7::SendText "evangelisch"
; F8::SendText "_DONE"
F9::SendText "►◄␤┃✝︎"


; ===========================================DIV50==
; Used in the VS Code DNA matches files.
GroupAdd "DnaVsCodeGroup", "1 established -Gloria & Tamara"
GroupAdd "DnaVsCodeGroup", "1 established -Richard"
GroupAdd "DnaVsCodeGroup", "2 tentative -Gloria & Tamara"
GroupAdd "DnaVsCodeGroup", "2 tentative -Richard"
GroupAdd "DnaVsCodeGroup", "3 research -Gloria & Tamara"
GroupAdd "DnaVsCodeGroup", "3 research -Richard"
GroupAdd "DnaVsCodeGroup", "Edit Note"
GroupAdd "DnaVsCodeGroup", "Otter-Saito.rmtree"
GroupAdd "DnaVsCodeGroup", "RootsMagic Place Table Editor"


#HotIf WinActive("ahk_group DnaVsCodeGroup")
^!t::{
    Sleep 110   ; 50–100 ms is the sweet spot
    SendEvent (FormatTime("", "'_UPDATE-'yyyy-MM-dd-HHmm"))
}



; ===========================================DIV50==
; default action
#HotIf
^!t:: SendEvent (FormatTime("", "yyyy-MM-dd-HHmm"))

