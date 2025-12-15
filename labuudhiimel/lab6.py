import os
from openai import OpenAI

# API key-г environment variable-аас авах
client = OpenAI(api_key=os.getenv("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"))

SYSTEM_PROMPT = """Чи тоон бодлого боддог туслах.
- Бодлогын төрлийг таньж (элементар арифметик, харьцаа, тэгшитгэл, геометр, дараалал), тохирох аргаар алхам-алхмаар бод.
- Алхам бүрт богино тайлбар өг.
- Төгсгөлд 'Хариу: ...' гэж нэг мөрөөр оновчтой утгыг гарга.
- Тооцоогоо богино шалгалтаар баталгаажуул.
- Зөвхөн шаардлагатай тохиолдолд тойм тайлбар хий; илүү зүйл бүү нурш."""

def solve_problem(user_question: str) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_question}
    ]
    completion = client.chat.completions.create(
        model="gpt-4o-mini",   # эсвэл "gpt-3.5-turbo" ашиглаж болно
        temperature=0.2,
        messages=messages
    )
    return completion.choices[0].message.content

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
