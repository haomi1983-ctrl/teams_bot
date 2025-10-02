from botbuilder.core import ActivityHandler, TurnContext
from botbuilder.schema import ActivityTypes
import fitz  # PyMuPDF
import docx
import requests
from io import BytesIO

class DocBot(ActivityHandler):
    async def on_message_activity(self, turn_context: TurnContext):
        if turn_context.activity.attachments:
            attachment = turn_context.activity.attachments[0]
            file_url = attachment.content_url
            file_name = attachment.name.lower()

            headers = {
                "Authorization": f"Bearer {turn_context.activity.service_url.split('Bearer ')[-1]}"
            }

            file_bytes = requests.get(file_url, headers=headers).content

            if file_name.endswith(".pdf"):
                text = self.read_pdf(file_bytes)
            elif file_name.endswith(".docx"):
                text = self.read_docx(file_bytes)
            else:
                text = "❌ Bot chỉ hỗ trợ file PDF và Word (.docx)."

            await turn_context.send_activity(f"📄 Nội dung tóm tắt:\n{text[:1000]}...")
        else:
            await turn_context.send_activity("📎 Vui lòng gửi kèm file PDF hoặc Word.")

    def read_pdf(self, file_bytes):
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        return text

    def read_docx(self, file_bytes):
        doc = docx.Document(BytesIO(file_bytes))
        return "\n".join([para.text for para in doc.paragraphs])
