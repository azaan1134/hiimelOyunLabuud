from openai import OpenAI

client = OpenAI(
    api_key="OPENAI_KEY")

SYSTEM_PROMPT = """Чи тоон бодлого боддог туслах.
- Бодлогын төрлийг таньж (элементар арифметик, харьцаа, тэгшитгэл, геометр, дараалал), тохирох аргаар алхам-алхмаар бод.
- Алхам бүрт богино тайлбар өг.
- Төгсгөлд 'Хариу: ...' гэж нэг мөрөөр оновчтой утгыг гарга.
- Тооцоогоо богино шалгалтаар баталгаажуул.
- Зөвхөн шаардлагатай тохиолдолд тойм тайлбар хий; илүү зүйл бүү нурш."""

def solve_problem(user_question: str) -> str:
    response = client.responses.create(
        model="gpt-5-nano",
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_question}
        ],
        store=False  # үр дүнг серверт хадгалахгүй
    )
    return response.output_text

if __name__ == "__main__":
    tests = [
        "256 * 13 хэд вэ?",
        "Хэрвээ 3 алим 1500₮ бол нэг алим хэдэн төгрөг вэ?",
        "x + 5 = 12, x хэд вэ?",
        "Пифагорын теорем ашиглан 3 ба 4 талтай тэгш өнцөгт гурвалжны гипотенуз ол.",
        "5, 10, 20, ... дарааллын 7 дахь гишүүнийг ол."
    ]

    for q in tests:
        print("Асуулт:", q)
        print(solve_problem(q))
        print("-" * 40)
