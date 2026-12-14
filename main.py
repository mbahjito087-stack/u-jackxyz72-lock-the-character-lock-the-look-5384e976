"""Write a dense, reusable character-lock formula for AI animation."""
import os

LINES = [
    "LOCK-LOOK Pippa ([slots]=reuse).",
    "1 SHEET: front/side/back/3-4+smile/frown/surprise+hands,plain bg=REF. Anchors:round face,amber eyes,teal bob,star clip L,freckles,mustard coat,red scarf,navy boots,4-head tall;#0E7C7B/#F2B705/#C0392B.",
    "2 SHOT:'[REF Pippa,same face/hair/outfit][action],[place],35/50mm,[light],2D storybook,seed4217,16:9.' Neg:'new face,hair/outfit change,extra fingers,morph,text,blur.'",
    "3 LOCK: REF/shot,char-ref .8-1/style .4;same seed/model;LoRA/adapter from 15-25 crops if avail;freeze wardrobe/props/bg;1 change/retake. Cuts:match pose/direction,last frame=next first.",
    "4 VOICE: 1 TTS/clone,alto 28,145wpm;audio first,<=12 words/shot,.3s pauses;lip-sync waveform,vowels=mouth,blink 12-20f. Ambience-28dB,music-18dB ducked,SFX on action.",
    "5 QC: reject drift/bad hands/flicker;inpaint,ref up,motion<=.3;deflicker,12->24fps,2x upscale last;export 1080p H.264 24fps sRGB -14LUFS.",
    "6 FIX drift:ref up,CFG/motion down;stiff:anticipation;lips:retime/shorten;muddy:relight/plain bg.",
]

def main():
    text = "\n".join(LINES) + "\n"
    assert len(text) <= 1000, len(text)
    out = "/output/entry.txt" if os.path.isdir("/output") else "output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(len(text))

if __name__ == "__main__":
    main()
