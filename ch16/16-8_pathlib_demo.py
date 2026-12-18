from pathlib import Path

folder = Path("logs")
folder.mkdir(exist_ok=True)                     # 폴더 만들기 (이미 있으면 그대로)
for day in ["1101", "1102", "1103"]:
    (folder / f"trip_{day}.txt").write_text(f"{day} 주행 기록\n", encoding="utf-8")

p = folder / "trip_1102.txt"                    # / 로 경로를 잇는다
print(p, p.exists())
print(p.name, p.stem, p.suffix)                 # 파일 이름, 이름만, 확장자
print(p.read_text(encoding="utf-8").strip())
print(Path("없는파일.txt").exists())

for f in sorted(folder.glob("*.txt")):           # 폴더 안의 .txt 파일 모두
    print(" -", f.name)
