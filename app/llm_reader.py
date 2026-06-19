from groq import Groq


class LLMReader:

    def __init__(self, api_key):

        self.client = Groq(
            api_key=api_key
        )

    def build_card_text(self, cards):

        card_text = ""

        for item in cards:

            card = item["card"]

            direction = (
                "Ngược"
                if item["reversed"]
                else "Xuôi"
            )

            meanings = card.get("meanings", {})

            light = meanings.get(
                "light_vi",
                meanings.get("light", [])
            )

            shadow = meanings.get(
                "shadow_vi",
                meanings.get("shadow", [])
            )

            keywords = card.get(
                "keywords_vi",
                card.get("keywords", [])
            )

            fortune = card.get(
                "fortune_telling_vi",
                card.get("fortune_telling", [])
            )

            questions = card.get(
                "questions_vi",
                card.get("Questions to Ask", [])
            )

            card_text += f"""

================================

Tên lá bài:
{card['name_vi']}

Trạng thái:
{direction}

Từ khóa:
{', '.join(keywords)}

Ý nghĩa thuận:
{chr(10).join('- ' + x for x in light)}

Ý nghĩa ngược:
{chr(10).join('- ' + x for x in shadow)}

Fortune telling:
{chr(10).join('- ' + x for x in fortune)}

Questions:
{chr(10).join('- ' + x for x in questions)}

"""

        return card_text

    def interpret(self, question, cards):

        card_text = self.build_card_text(cards)

        system_prompt = """
Bạn là Tarot Reader chuyên nghiệp.

QUY TẮC QUAN TRỌNG:

- Chỉ được sử dụng dữ liệu được cung cấp.
- Không được thêm ý nghĩa Tarot ngoài dữ liệu.
- Không được dự đoán tương lai chắc chắn.
- Không được khẳng định điều gì sẽ xảy ra.
- Chỉ được phân tích xu hướng, góc nhìn và lời khuyên.
- Trả lời bằng tiếng Việt tự nhiên.
"""

        user_prompt = f"""
CÂU HỎI:

{question}

================================

DỮ LIỆU CÁC LÁ BÀI

{card_text}

================================

Hãy viết theo cấu trúc:

## Ý nghĩa

Giải thích từng lá bài dựa trên dữ liệu.

## Tổng thể

Kết nối các lá bài lại với nhau.

## Góc nhìn

Phân tích câu hỏi dựa trên trải bài.

## Lời khuyên

Đưa ra các hành động cụ thể.

## Câu hỏi để suy ngẫm

Tạo 3 câu hỏi phản tư dựa trên các lá bài.
"""

        response = self.client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],

            temperature=0.7,
            max_tokens=1200
        )

        return response.choices[0].message.content