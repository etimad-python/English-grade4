# -*- coding: utf-8 -*-
"""Offline basic English writing checker for Grade 4; no Gemini or external API."""
import re
import streamlit as st

REPLACEMENTS = {
    "mi": ("my", "ضمير الملكية my يُكتب بحرف y"),
    "mii": ("my", "ضمير الملكية my"),
    "fiv": ("five", "تهجئة five"),
    "wiwh": ("with", "تهجئة كلمة with"),
    "senc": ("senses", "الكتابة الصحيحة لكلمة senses"),
    "sence": ("sense", "الكتابة الصحيحة لكلمة sense"),
    "sens": ("sense", "الكتابة الصحيحة لكلمة sense"),
    "becuse": ("because", "تهجئة because"),
    "freind": ("friend", "تهجئة friend"),
    "frend": ("friend", "تهجئة friend"),
    "animlas": ("animals", "تهجئة animals"),
    "commnunity": ("community", "تهجئة community"),
    "communitiy": ("community", "تهجئة community"),
    "beutiful": ("beautiful", "تهجئة beautiful"),
    "plai": ("play", "تهجئة play"),
    "hapy": ("happy", "تهجئة happy"),
    "thier": ("their", "تهجئة their"),
}


def check_text(text):
    """Return conservative corrections and feedback. Does not claim full grammar accuracy."""
    notes = []
    fixed = text.strip()
    if not fixed:
        return "", ["اكتبي جملة أولًا."], 0, 0
    words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", fixed)
    def spelling(match):
        word = match.group(0)
        item = REPLACEMENTS.get(word.lower())
        if not item:
            return word
        replacement, reason = item
        notes.append(f"✏️ {word} → {replacement}: {reason}.")
        return replacement.capitalize() if word[0].isupper() else replacement
    fixed = re.sub(r"[A-Za-z]+", spelling, fixed)
    # Small, high-confidence grammar patterns, not a general grammar engine.
    patterns = [
        (r"\b[Ii]\s+has\b", "I have", "بعد I نستخدم have وليس has"),
        (r"\b[Ii]\s+is\b", "I am", "بعد I نستخدم am"),
        (r"\b[Ss]he\s+are\b", "She is", "بعد she نستخدم is"),
        (r"\b[Hh]e\s+are\b", "He is", "بعد he نستخدم is"),
        (r"\b[Tt]hey\s+is\b", "They are", "بعد they نستخدم are"),
        (r"\b[Ww]e\s+is\b", "We are", "بعد we نستخدم are"),
        (r"\b[Ii]\s+can\s+se\b", "I can see", "الفعل see يكتب بحرفي e"),
    ]
    for pattern, replacement, reason in patterns:
        new, count = re.subn(pattern, replacement, fixed)
        if count:
            fixed = new
            notes.append("🧠 " + reason + ".")
    fixed = re.sub(r"\s+([,.!?])", r"\1", fixed)
    fixed = re.sub(r"([,.!?])(?=[A-Za-z])", r"\1 ", fixed)
    fixed = re.sub(r"[ \t]+", " ", fixed)
    # Capitalize the pronoun I, and sentence starts.
    new = re.sub(r"\bi\b", "I", fixed)
    if new != fixed:
        notes.append("🔠 الضمير I يُكتب بحرف كبير.")
    fixed = new
    if fixed and fixed[0].isalpha() and fixed[0].islower():
        fixed = fixed[0].upper() + fixed[1:]
        notes.append("🔠 ابدئي الجملة بحرف كبير.")
    fixed = re.sub(r"([.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), fixed)
    if fixed[-1] not in ".!?":
        fixed += "."
        notes.append("🔵 ضعي نقطة في نهاية الجملة.")
    sentence_count = len(re.findall(r"[.!?]", fixed))
    if len(words) < 20:
        notes.append("💡 لو المطلوب براجراف، حاولي تكتبي 20 كلمة أو أكثر.")
    if sentence_count < 4:
        notes.append("💡 حاولي تكتبي أربع جمل قصيرة على الأقل لو المطلوب براجراف.")
    if not notes:
        notes.append("🌟 لم أجد أخطاء من القائمة المحدودة التي أفحصها. راجعي المعنى والقواعد مع المعلمة.")
    return fixed, notes, len(words), sentence_count


def show_corrector():
    st.header("✍️ المصحح الأساسي للبراجراف")
    st.success("✅ يعمل دون Gemini أو API أو إرسال النص لخدمة خارجية.")
    st.caption("تصحيح إرشادي محدود: ليس مدققًا شاملًا للإملاء أو القواعد أو المعنى.")
    topic = st.text_input("عنوان البراجراف", key="basic_topic", max_chars=120)
    method = st.radio("طريقة الإدخال", ["✍️ كتابة", "📷 كاميرا", "🖼️ رفع صورة"], horizontal=True, key="basic_method")
    upload = None
    if method == "📷 كاميرا":
        upload = st.camera_input("صوّري الورقة", key="basic_camera")
    elif method == "🖼️ رفع صورة":
        upload = st.file_uploader("ارفعي صورة JPG أو PNG", type=["jpg", "jpeg", "png"], key="basic_upload")
    if upload is not None:
        st.image(upload, caption="صورة الواجب", width=350)
        st.info("📷 الصورة للمعاينة فقط. لا توجد قراءة تلقائية للخط في هذا الإصدار. اكتبي النص الظاهر في الصورة بالأسفل لتصحيحه.")
    text = st.text_area("اكتبي النص الإنجليزي هنا", height=180, max_chars=3000, key="basic_text")
    if st.button("✅ راجع كتابتي", key="basic_check", type="primary"):
        if not text.strip():
            st.warning("اكتبي جملة أو فقرة أولًا.")
            return
        corrected, notes, count, sentences = check_text(text)
        st.subheader("📊 ملخص الكتابة")
        c1, c2 = st.columns(2)
        c1.metric("عدد الكلمات", count)
        c2.metric("عدد الجمل التقريبي", sentences)
        st.subheader("📝 النص بعد التصحيحات الأساسية")
        st.info(corrected)
        st.subheader("💡 ملاحظات للطالب")
        for note in notes:
            st.write(note)
        st.caption("التصحيحات اقتراحات آلية مبنية على قواعد محدودة؛ راجعيها قبل اعتمادها.")

def render():
    show_corrector()

def main():
    show_corrector()

if __name__ == "__main__":
    st.set_page_config(page_title="Basic Paragraph Corrector", page_icon="✍️")
    show_corrector()

