"""Print a reusable character-consistency formula (<=1000 chars)."""

# Angle: treat identity/voice as lockfiles - pasted verbatim, never paraphrased.
FORMULA = """SABLE LOCKFILE (clock-repair girl)
1 IDENTITY.lock verbatim: 'Sable,12,4.5-head,round face,amber eye,brass monocle,teal chin bob+1 cowlick,mustard coat,red scarf,boots,#0F766E/#D97706/#7F1D1D,cel shade.' Sheet: front/side/back,6 expressions,4 poses; freeze.
2 SHOT=[IDENTITY.lock]+1 action+camera(lens/move)+set(3 props)+light(dir/color)+'same face/outfit'; NEG='new hair,age shift,extra fingers,logo,photo'. 1 action/3-5s.
3 CONTINUITY: fixed seed; ref/LoRA w=.75 if supported; next shot's first frame=prev last frame; log wardrobe/prop/bg state per shot; reroll seed offset, never redesign.
4 VOICE.lock: 1 TTS profile(alto,150wpm,rasp,same EQ/reverb); <=12 words/shot; audio first, lip-sync+captions from it; ambience-24dB,music-18dB,SFX on beats.
5 QC reject: face/hair/scarf drift,broken hands,flicker>2f,lip drift>80ms. Repair inpaint,2x upscale,interp.24fps,denoise; export 1080x1920 H.264,-14LUFS.
FIX: drift->w=.85; mushy face->tighter crop; voice shift->regen line; bg jump->reuse plate."""

if __name__ == "__main__":
    assert len(FORMULA) <= 1000, len(FORMULA)
    print(FORMULA)
