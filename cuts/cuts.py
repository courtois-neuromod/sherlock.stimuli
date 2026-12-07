import argparse
import glob
import os

from pydub import AudioSegment

CHAPTERS = {'chapter-02', 'chapter-03', 'chapter-04', 'chapter-05', 'chapter-06'}
ONSET_MS = 4 * 1000
RUN_DURATION_MS = 10 * 60 *1000  
N_RUNS = 3
OUTPUT_DIR = "TheAdventuresOfSherlockHolmes"
REPLAY_DURATION = 10 * 1000


def cut_mp3(source_dir):
    if not os.path.isdir(source_dir):
        print(f"{source_dir} is not a directory")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for path in glob.glob(os.path.join(source_dir, "*.mp3")):
        chapter = os.path.basename(path)[:10].replace(' ', '-').lower()
        if chapter not in CHAPTERS:
            continue

        audio = AudioSegment.from_mp3(path)
        for i in range(N_RUNS):
            if i==0:
                start = ONSET_MS + RUN_DURATION_MS * i
                end = start + RUN_DURATION_MS
            else: 
                start = ONSET_MS + RUN_DURATION_MS * i - REPLAY_DURATION
                end = start + RUN_DURATION_MS + REPLAY_DURATION

            cut = audio[start:end]

            cut_path = os.path.join(OUTPUT_DIR, f"task-sherlock_{chapter}_run{1+i:02}.wav")
            cut.export(cut_path, format="wav")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog="sherlock cutter",
        description="Cut Sherlock Holmes .mp3 files into fixed-length chunks",
    )
    parser.add_argument('-s', '--source_data', default='source_data')
    args = parser.parse_args()
    cut_mp3(args.source_data)