#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes one compact, repeatable AI animation video formula to
/output/entry.txt (1-1000 chars, UTF-8). The formula names the prompt
template, the step-by-step workflow, the tool chain and exact settings,
and locks character, sound and visual quality across every scene,
applied scene by scene to Milo the Orange Cat and the Rain Lantern.
"""

import os

ENTRY = (
    "LOCKED AI ANIMATION FORMULA. "
    "TEMPLATE: '[STYLE], [CHARACTER], [ACTION], [SETTING], [LIGHT], "
    "[CAMERA], [MOTION]. Seed [SEED].' "
    "WORKFLOW: 1) Character sheet. "
    "2) Ref still (Midjourney --ar 9:16 --seed 4242), reused as video ref "
    "every scene. "
    "3) Sheet + seed 4242 in every prompt. "
    "4) 5s clips in Runway Gen-4 / Kling 2.1. "
    "5) Edit CapCut, upscale Topaz. "
    "CHARACTER LOCK: Milo, small orange tabby, big green eyes, blue "
    "knitted scarf: same sheet + seed 4242 + ref image, never re-roll. "
    "SOUND LOCK: one voice per character \u2014 Milo's warm meow, "
    "ElevenLabs 'Finn' 0.5; SFX soft rain + lantern chime; MUSIC piano "
    "72 BPM, same track all scenes. "
    "QUALITY LOCK: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm "
    "light, slow push-in, low motion brush. "
    "MILO AND THE RAIN LANTERN: S1 Milo walks alone in rain, lantern "
    "unlit. S2 lantern glows gold, rain turns to sparkles. S3 Milo "
    "shares the light under one big umbrella. "
    "CARRY-OVER: end each clip on the next scene's first frame; "
    "re-check sheet, seed, voice."
)


BANNED = ("PXIO", "quoter", "swap", "claim", "$0")


def main():
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    lowered = text.lower()
    for word in BANNED:
        assert word.lower() not in lowered, f"banned word in entry: {word}"
    text.encode("utf-8")  # gate requires valid UTF-8
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
