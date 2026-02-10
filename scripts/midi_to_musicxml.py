#!/usr/bin/env python3
"""
指定ディレクトリ内のMIDIファイルをMusicXMLに一括変換するスクリプト。
"""
import argparse
import os
import glob
import partitura as pt


def main():
    parser = argparse.ArgumentParser(description="MIDIファイルをMusicXMLに変換")
    parser.add_argument(
        "input_dir",
        default="/home/ktakemoto/data/pops/score_midi_duration100%",
        nargs="?",
        help="MIDIファイルが入ったディレクトリ",
    )
    parser.add_argument(
        "-o", "--output-dir",
        default=None,
        help="出力ディレクトリ（未指定の場合は入力と同じ）",
    )
    parser.add_argument(
        "-e", "--ext",
        default=".musicxml",
        choices=[".musicxml", ".xml"],
        help="出力拡張子",
    )
    args = parser.parse_args()

    input_dir = os.path.abspath(args.input_dir)
    output_dir = args.output_dir
    if output_dir is None:
        output_dir = input_dir
    output_dir = os.path.abspath(output_dir)
    os.makedirs(output_dir, exist_ok=True)

    mid_files = sorted(glob.glob(os.path.join(input_dir, "*.mid")))
    if not mid_files:
        print(f"MIDIファイルが見つかりません: {input_dir}")
        return

    print(f"入力: {input_dir} ({len(mid_files)} ファイル)")
    print(f"出力: {output_dir}\n")

    for mid_path in mid_files:
        base = os.path.splitext(os.path.basename(mid_path))[0]
        out_path = os.path.join(output_dir, base + args.ext)
        try:
            score = pt.load_score(mid_path)
            pt.save_musicxml(score, out_path)
            print(f"  OK: {base}")
        except Exception as e:
            print(f"  NG: {base} -- {e}")


if __name__ == "__main__":
    main()
