import streamlit as st
def show_paragraph():
 st.header('✍️ تعلم كتابة البراجراف')
 st.markdown('**مثال تدريبي:** My pet\n\n1. ابدأ بجملة تعرف الموضوع.\n2. أضف جملتين تصفان التفاصيل.\n3. اختم بجملة بسيطة.')
 st.text_area('اكتب محاولتك بالإنجليزية',key='practice_paragraph')
 st.info('هذه مساحة تدريب. التصحيح الذكي في التبويب التالي عند إعداد مفتاح الخدمة.')
