for name in ["numpy", "matplotlib", "pandas"]:
    try:
        module = __import__(name)       # 이름(글자)으로 모듈 가져오기
        print(f"{name}: 설치됨 (버전 {module.__version__})")
    except ModuleNotFoundError:
        print(f"{name}: 설치되어 있지 않습니다 → pip install {name}")
