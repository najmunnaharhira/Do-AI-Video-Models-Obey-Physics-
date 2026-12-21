"""Compare the sampled coffee-pour edits with ARCH-055 at matched offsets."""
import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

import av
from PIL import ImageChops, ImageStat

STARTS = {"ARCH-053": 52.5, "ARCH-054": 50.5, "ARCH-055": 51.5,
          "ARCH-056": 51.5, "ARCH-057": 50.5}


def samples(path, start):
    with av.open(str(path)) as video:
        video.seek(int((start - 1) * av.time_base))
        for frame in video.decode(video=0):
            if frame.time < start:
                continue
            yield frame.time, frame.reformat(width=90, height=160, format="gray").to_image()
            start += 0.125
            if start >= STARTS[path.stem] + 1.5:
                return


def compare(folder):
    manifest = Path(__file__).resolve().parents[1] / "R04_raw_manifest.json"
    assets = json.loads(manifest.read_text(encoding="utf-8-sig"))["files"]
    hashes = {row["asset_id"]: row["drive_sha256"] for row in assets}
    sequences = {}
    for key, start in STARTS.items():
        path = folder / (key + ".mp4")
        if key != "ARCH-055" and not path.is_file():
            print(f"Skipping unavailable {key}", file=sys.stderr)
            continue
        with path.open("rb") as source:
            if hashlib.file_digest(source, "sha256").hexdigest() != hashes[key]:
                raise ValueError(f"Checksum mismatch for {key}")
        sequences[key] = list(samples(path, start))
        if len(sequences[key]) != 12:
            raise ValueError(f"Incomplete interval for {key}")

    reference = sequences["ARCH-055"]
    for key, sequence in sequences.items():
        errors = []
        for (_, frame), (_, target) in zip(sequence, reference, strict=True):
            diff = ImageChops.difference(frame, target)
            errors.append(ImageStat.Stat(diff).mean[0])
        yield key, sequence[0][0], sequence[-1][0], len(errors), round(sum(errors)/len(errors), 3)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    rows = list(compare(parser.parse_args().folder))
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(["asset_id", "first_pts_s", "last_pts_s", "frames", "mean_absolute_gray_difference_0_255"])
    output.writerows(rows)
