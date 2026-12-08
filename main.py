"""Scene-Locked Milo formula: writes the entry text to /output/entry.txt."""
import os
import pathlib

LINES = [
    "SCENE-LOCKED MILO: only the verb changes.",
    "LOCK CARD, verbatim always: 'Milo, chubby orange tabby kitten, cream muzzle+belly, 3 forehead stripes, amber eyes, ringed tail, brass bell, no clothes.' No extra limbs/text/cats.",
    "TEMPLATE: [LOCK]+[action]+[rainy cobblestones, paper lantern]+[amber vs blue rain, Pixar 3D]+[35mm push-in] --cref MILO --cw 100 --sref LOOK --seed 7301",
    "TOOLS: Midjourney v6 --ar 16:9 --style raw; Runway Gen-4 i2v 5s/24fps motion 3/10, locked camera, first+last frame; ElevenLabs meow M-01 pitch+0; CapCut teal-amber LUT, grain 12%.",
    "SOUND: same rain bed -24dB + lantern hum 196Hz every scene; piano E-G-B 72BPM adds a note/scene; bell only on steps.",
    "SCENES: 1 Wide Milo enters wet street, lantern dark. 2 Close paw taps lantern, hum+glow. 3 Tracking carries lit lantern, reflections streak. 4 Wide glow warms street, looks up, final note.",
    "FLOW: lock>refs>stills>approve>animate>sound>grade. QC: reject stripes/bell/eyes/hum drift; regen that scene only. Last frame=next first.",
]

FORMULA = "\n".join(LINES)


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")
    print(len(FORMULA))


if __name__ == "__main__":
    main()
