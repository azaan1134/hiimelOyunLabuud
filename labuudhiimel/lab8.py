from openai import OpenAI
from nltk.translate.bleu_score import sentence_bleu
import sacrebleu
import os

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Prompt-ууд
prompts = [
    "Монгол хэлний боловсруулалтын ирээдүй ямар байх вэ?",
    "5 жилийн дараа Монгол хэлний боловсруулалт хэрхэн сайжрах вэ?",
    "Монгол хэлний боловсруулалтыг боловсролын салбарт хэрхэн ашиглах вэ?",
    "Монгол хэл дээр утга зүйн шинжилгээ хийхдээ ямар технологи ашигладаг вэ? Жишээ авч тайлбарла.",
    "Монгол хэлний боловсруулалт яагаад чухал вэ?",
    "Монгол хэлний боловсруулалтын талаарх 3 баримт бичнэ үү.",
    "Монгол хэлний боловсруулалт ирээдүйд ямар байх талаар өгүүлэл бич."
]

# Хүний бичсэн reference хариултууд
references = [
    "Монгол хэлний боловсруулалт ирээдүйд илүү боловсронгуй, боловсролын салбарт өргөн хэрэглэгдэнэ.",
    "Монгол хэлний боловсруулалт 5 жилийн дараа боловсрол, судалгааны салбарт илүү үр дүнтэй болно.",
    "Монгол хэлний боловсруулалтыг боловсролын салбарт ашигласнаар оюутнууд илүү үр дүнтэй суралцана.",
    "Монгол хэлний утга зүйн шинжилгээ хийхэд NLP технологи, токенизаци, POS tagging зэрэг ашигладаг.",
    "Монгол хэлний боловсруулалт нь хэлний өв, соёлыг хадгалах, боловсролд ашиглахад чухал.",
    "Монгол хэлний боловсруулалтын 3 баримт: NLP хөгжүүлэлт, боловсролд ашиглалт, соёлын хадгалалт.",
    "Монгол хэлний боловсруулалт ирээдүйд илүү боловсронгуй болж, боловсрол, соёлын салбарт өргөн ашиглагдана."
]

# Текст үүсгэх
outputs = []

for prompt in prompts:
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Та Монгол хэл дээр товч бөгөөд ойлгомжтой хариулна."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.8,
        max_tokens=120
    )
    outputs.append(response.choices[0].message.content)

# Үр дүн хэвлэх
print("===== ЗАГВАРЫН ҮР ДҮН =====")
for i, output in enumerate(outputs):
    print(f"\nPrompt {i+1}: {prompts[i]}")
    print(f"Generated: {output}")

# BLEU (nltk)
print("\n===== BLEU (nltk) =====")
for i, output in enumerate(outputs):
    reference = [references[i].split()]
    hypothesis = output.split()
    score = sentence_bleu(reference, hypothesis)
    print(f"Prompt {i+1} BLEU: {score:.2f}")

# BLEU (sacrebleu)
print("\n===== BLEU (sacrebleu) =====")
for i, output in enumerate(outputs):
    score = sacrebleu.corpus_bleu([output], [[references[i]]])
    print(f"Prompt {i+1} BLEU: {score.score:.2f}")
