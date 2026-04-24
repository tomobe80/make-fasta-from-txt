# `.txt` 形式のDNAシーケンスファイルをまとめてFASTAファイルに変換するスクリプト

`make_fasta_from_txt.py` は、指定したフォルダ内にある `.txt` ファイルを読み込み、複数のDNAシーケンスを1つのFASTA形式ファイルにまとめるためのPythonスクリプトです。

変異体作成などの実験で、複数のSangerシーケンス結果を確認する場合や、複数の変異体候補をまとめてアラインメントしたい場合に使用することを想定しています。

たとえば、複数サンプルのシーケンスを依頼した際に、`sanger_read_1.txt`、`sanger_read_2.txt`、`sanger_read_3.txt` のような `.txt` 形式のファイルとして結果を受け取ることがあります。本スクリプトでは、これらの `.txt` ファイルをまとめてFASTAファイルに変換できます。

## ファイル構成

```text
make_fasta_from_txt.py
example_input/
├── original_DNA.txt
├── primer_mut1_forward.txt
├── primer_mut2_forward.txt
├── primer_mut3_forward.txt
├── sanger_read_1.txt
├── sanger_read_2.txt
└── sanger_read_3.txt
```

`example_input` フォルダ内のファイルは、動作確認用の人工配列です。

- `original_DNA.txt`: 変異導入前のDNA配列
- `primer_mut1_forward.txt`: 変異体1の作成に用いたプライマー配列
- `primer_mut2_forward.txt`: 変異体2の作成に用いたプライマー配列
- `primer_mut3_forward.txt`: 変異体3の作成に用いたプライマー配列
- `sanger_read_1.txt`: 変異体1のSangerシーケンス結果を想定した配列
- `sanger_read_2.txt`: 変異体2のSangerシーケンス結果を想定した配列
- `sanger_read_3.txt`: 変異体3のSangerシーケンス結果を想定した配列

これらは実際の実験で使用した配列やシーケンス結果ではありません。また、プライマー設計の指針を示すものでもありません。実際のプライマー設計を行う場合は、使用する酵素や変異導入法に応じた製品マニュアルやメーカー資料を参照してください。

## 使用方法

### 1. `.txt` ファイルをFASTA形式に変換する

Python 3 が実行できる環境で、以下のコマンドを実行します。

```bash
python3 make_fasta_from_txt.py example_input/
```

実行後、以下のFASTAファイルが作成されます。

```text
example_input/combined.fasta
```

各FASTAエントリー名は、元の `.txt` ファイル名から自動で作成されます。たとえば、`original_DNA.txt` はFASTAファイル内で以下のように出力されます。

```text
>original_DNA
```

### 2. Clustal Omegaでアラインメントする

作成したFASTAファイルを用いて、Clustal Omegaでマルチプルアラインメントを行います。

```bash
clustalo -i example_input/combined.fasta -o example_input/aligned.fasta --force --outfmt=fasta
```

実行後、以下のアラインメント済みFASTAファイルが作成されます。

```text
example_input/aligned.fasta
```

### 3. BioEditなどでアラインメント結果を確認する

1. BioEditを起動します。
2. `File` → `Open` から `aligned.fasta` を開きます。
3. `original_DNA`、各プライマー配列、各Sanger readがどの位置に対応するかを確認します。
4. 目的の変異が導入されているか、想定外の変異や欠失がないかを確認します。

結果の確認例を以下に示します。

![Alignment example](fig1.png)

Clustal Omegaでアラインメントした後、BioEditで `aligned.fasta` を開いた例です。

## 注意点

このスクリプトは、`.txt` ファイル中の英字をすべて配列として読み込みます。そのため、入力する `.txt` ファイルにはコメントや説明文を入れず、配列のみを記載してください。

たとえば、以下のようなファイルを想定しています。

```text
ATGCGTACGTTAGCTAGCTAGCTAGCTA
```

以下のように説明文を含むファイルは想定していません。

```text
sample 1 sequence:
ATGCGTACGTTAGCTAGCTAGCTAGCTA
```

この場合、`sample sequence` などの英字も配列として読み込まれてしまいます。

## 実行環境

- Python 3
- Clustal Omega（アラインメントを行う場合）
- BioEdit、Jalview、AliViewなどのビューア（結果確認用）

## 補足

Windows環境でClustal Omegaを使う場合は、WSL2上のUbuntuなどでPython 3とClustal Omegaを実行し、作成された `aligned.fasta` をWindows側のBioEditで開くと確認しやすいです。
