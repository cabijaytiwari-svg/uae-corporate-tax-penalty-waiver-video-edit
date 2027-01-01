#!/bin/bash
# Voice clean-up, music ducking, loudness to -14 LUFS
set -e
ffmpeg -v error -y -i voice_raw.wav -af "equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=7" -ar 48000 voice.wav
ffmpeg -v error -y -i voice.wav -i music.wav -i sfx.wav -filter_complex "[0]aformat=channel_layouts=stereo,apad=whole_dur=30,asplit[v][k];[1]volume=0.34[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=380[d];[v][d][2]amix=3:normalize=0,atrim=0:30,loudnorm=I=-14:TP=-1.5:LRA=8" -ar 48000 mix.wav
