# SPEC: main.py for "Lock the Character, Lock the Look" (make.fun program/v1)

Program requirements:
- Python 3.13, stdlib only, file `main.py` at repo root.
- On run: ensure `/output` exists, write ONE text string to `/output/entry.txt`
  (UTF-8, trailing newline), print the text, exit 0.
- The text is an AI-video formula for a short animated story, ORIGINAL character,
  MUST be <= 1000 characters INCLUDING the trailing newline. Verify with len().
- Keep the formula dense and concrete: numbered steps, exact defaults, checkable rules.

Structure the string as a single F-string-free plain string constant (triple-quoted
or "\n".join of lines) named ENTRY. Include these 7 numbered sections, in order:

1. CHARACTER LOCK (original char: Mika, round teal robot postman) — reference sheet
   prompts (turnaround front/3-4/side/back on flat white; 6-face expression sheet)
   + identity anchors: exact anchor clause "Mika, 3.5-heads-tall round teal robot,
   one amber lens eye, rust scarf, cream accents" repeated verbatim in EVERY shot
   prompt + hex palette (#2AA8A0 teal, #F5A623 amber, #E07840 rust, #F4F1EA cream).
2. SCENE & SHOT TEMPLATE with slots: [SHOT n][CAM wide|med|close][ACT verb phrase
   <=8 words][LIGHT soft key left][STYLE 2D cel, 24fps][ANCHOR clause][REF sheet img]
   + one negative prompt: "extra limbs, face morph, text, watermark, style shift,
   palette drift".
3. CONTINUITY RULES: same seed per scene family; sheet image as reference weight 0.7;
   train LoRA on 20 sheet crops if tool supports; wardrobe/prop lock (scarf always on,
   satchel prop); background palette card reused; transitions = image-to-video from
   previous shot's last frame.
4. SOUND: fixed voice profile (warm mid-pitch child TTS, one voice id for all lines);
   dialogue <=2s per line, cut on mouth-open; lip-sync from audio-track visemes;
   ambience per location; one music motif; SFX list cued to each action beat.
5. QC: 2x upscale, RIFE 2x frame interpolation, temporal denoise for flicker,
   frame-check amber eye + scarf every 10 frames; export H.264 1080p 24fps.
6. TROUBLESHOOT CHECKLIST: face drift -> raise ref weight to 0.85; voice changes ->
   re-render TTS same id; flicker -> lock seed + denoise; extra limbs -> add negative
   + reduce motion; palette drift -> restate hex anchors.
7. Keep it one continuous text, sections labelled 1-6 (character/template/continuity/
   sound/QC/troubleshoot), no markdown headers heavier than "N." numbering.

After writing main.py, run `python3 -P -s main.py` with /output pointing to a temp
dir if needed (mkdir -p /output) and confirm len(text) <= 1000 (count WITHOUT the
newline too, to be safe aim <= 995 chars + newline).
