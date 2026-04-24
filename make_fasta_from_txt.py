from pathlib import Path
import argparse
import sys


def read_sequence_from_txt(txt_path: Path) -> str:
    """
    .txt ファイルから配列文字列を読み取る。
    改行・空白を除去し、英字のみを連結する。
    """
    text = txt_path.read_text(encoding="utf-8", errors="ignore")

    # 空白や改行を除去し、英字のみ残す
    seq = "".join(ch for ch in text if ch.isalpha()).upper()

    return seq


def wrap_sequence(seq: str, width: int = 80) -> str:
    """FASTA用に配列を折り返す。"""
    return "\n".join(seq[i:i + width] for i in range(0, len(seq), width))


def main():
    parser = argparse.ArgumentParser(
        description="ディレクトリ内の .txt ファイルをまとめて FASTA 形式にする"
    )
    parser.add_argument(
        "input_dir",
        nargs="?",
        default=".",
        help=" .txt ファイルがあるディレクトリ（省略時は現在のディレクトリ）"
    )
    parser.add_argument(
        "-o", "--output",
        default="combined.fasta",
        help="出力する FASTA ファイル名（デフォルト: combined.fasta）"
    )
    args = parser.parse_args()

    input_dir = Path(args.input_dir)

    if not input_dir.is_dir():
        print(f"エラー: ディレクトリが見つかりません: {input_dir}", file=sys.stderr)
        sys.exit(1)

    txt_files = sorted(input_dir.glob("*.txt"))

    if not txt_files:
        print(f"エラー: {input_dir} に .txt ファイルがありません。", file=sys.stderr)
        sys.exit(1)

    fasta_entries = []
    skipped_files = []

    for txt_file in txt_files:
        seq_name = txt_file.stem
        seq = read_sequence_from_txt(txt_file)

        if not seq:
            skipped_files.append(txt_file.name)
            continue

        fasta_entry = f">{seq_name}\n{wrap_sequence(seq)}"
        fasta_entries.append(fasta_entry)

    if not fasta_entries:
        print("エラー: 有効な配列を含む .txt ファイルがありませんでした。", file=sys.stderr)
        sys.exit(1)

    output_path = input_dir / args.output
    output_path.write_text("\n".join(fasta_entries) + "\n", encoding="utf-8")

    print(f"FASTAファイルを作成しました: {output_path}")
    print(f"取り込んだファイル数: {len(fasta_entries)}")

    if skipped_files:
        print("以下のファイルは配列が読めなかったためスキップしました:")
        for name in skipped_files:
            print(f"  - {name}")


if __name__ == "__main__":
    main()