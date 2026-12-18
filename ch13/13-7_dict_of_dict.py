fleet = {
    "KM1001": {"model": "Avante", "km": 32000, "services": ["Engine oil"]},
    "KM2002": {"model": "Sonata", "km": 81500, "services": ["Tire", "Brake pad"]},
}
plate = "KM2002"
info = fleet[plate]                     # 차량 번호로 바로 찾기
print(plate, info["model"], info["km"])
print("정비 기록:", info["services"])

fleet["KM2002"]["km"] += 120            # 안쪽 값 바꾸기
fleet["KM1001"]["services"].append("Wiper")
for p, d in fleet.items():
    print(p, d["model"], d["km"], len(d["services"]), "건")
