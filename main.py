from pathlib import Path

ENTRY = """1.CHARACTER LOCK: Mika robot-postman; ref prompts: flat-white turnaround front/3-4/side/back + 6-face expressions. Mika 3.5-heads-tall teal robot, amber lens, rust scarf, cream accents. Hex:#2AA8A0 teal,#F5A623 amber,#E07840 rust,#F4F1EA cream.
2.SCENE&SHOT TEMPLATE: [SHOT n][CAM wide|med|close][ACT <=8 words][LIGHT soft key][STYLE 2D cel, 24fps][ANCHOR clause][REF img]; negative: limbs,morph,text,watermark,style shift,palette drift.
3.CONTINUITY: same seed/family; sheet ref weight 0.7; LoRA=20 crops; scarf on+satchel locked; BG palette card reused; transitions=img2vid(previous last frame).
4.SOUND: child TTS,one voice id; dialogue<=2s/line,cut on mouth; lip-sync=visemes; ambience;one music motif;SFX cued/beat.
5.QC:2x upscale,RIFE 2x frame interp,temporal denoise; frame-check amber eye+scarf/10f; export H.264 1080p 24fps.
6.TROUBLESHOOT: face drift→ref 0.85;voice→same TTS id;flicker→lock seed+denoise;limbs→negative+reduce motion;palette→restate hex."""

assert len(ENTRY) <= 995
output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
