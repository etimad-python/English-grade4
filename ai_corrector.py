import streamlit as st
from PIL import Image
from google import genai

def show_corrector():
 st.header('📸 مصحح البراجراف الذكي')
 st.caption('استخدم صورة واضحة دون اسم الطالب أو بياناته الشخصية. راجع النص المستخرج قبل الاعتماد على التصحيح.')
 topic=st.text_input('عنوان البراجراف')
 method=st.radio('طريقة الإدخال',['كتابة','كاميرا','رفع صورة'],horizontal=True)
 text=''; image=None
 if method=='كتابة': text=st.text_area('اكتب البراجراف')
 elif method=='كاميرا': image=st.camera_input('صور صفحة الكراسة')
 else: image=st.file_uploader('اختر صورة',type=['png','jpg','jpeg'])
 if st.button('ابدأ التصحيح',type='primary'):
  if not topic.strip() or (not text.strip() and image is None): st.warning('أدخل العنوان والبراجراف أولًا'); return
  if 'GEMINI_API_KEY' not in st.secrets: st.error('أضيفي GEMINI_API_KEY إلى Streamlit Secrets لتفعيل التصحيح.'); return
  try:
   client=genai.Client(api_key=st.secrets['GEMINI_API_KEY'])
   prompt=('أنت معلم إنجليزي للصف الرابع الابتدائي في مصر. الموضوع: '+topic+'. '
    'إذا كانت المدخلات صورة فاستخرج النص أولًا، واذكر أن قراءة الخط قد تخطئ. '
    'اعرض النص المقروء، ثم الأخطاء الإملائية والنحوية وتصحيحها وشرحها بالعربية المبسطة، '
    'ثم نموذجًا محسّنًا قصيرًا. لا تخترع كلمات غير مقروءة ولا تمنح درجة رسمية.')
   content=[prompt,Image.open(image)] if image is not None else [prompt,text]
   result=client.models.generate_content(model='gemini-2.5-flash',contents=content)
   st.markdown(result.text or 'لم تصل نتيجة واضحة؛ جرّب صورة أوضح.')
  except Exception:
   st.error('تعذر التصحيح. راجعي إعدادات الخدمة والاتصال ثم حاولي مجددًا.')
