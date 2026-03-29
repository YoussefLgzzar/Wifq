import streamlit as st
import numpy as np

# --- 1. القوالب الثابتة (التسكين الأصلي بناءً على المصادر) ---
def get_preset_template(n):
    if n == 3: # المثلث
        return np.array([[8, 1, 6], [3, 5, 7], [4, 9, 2]])
    elif n == 4: # المربع
        return np.array([[16, 2, 3, 13], [5, 11, 10, 8], [9, 7, 6, 12], [4, 14, 15, 1]])
    elif n == 5: # المخمس
        return np.array([[17, 24, 1, 8, 15], [23, 5, 7, 14, 16], [4, 6, 13, 20, 22], [10, 12, 19, 21, 3], [11, 18, 25, 2, 9]])
    elif n == 6: # المسدس
        return np.array([[35, 1, 6, 26, 19, 24], [3, 32, 7, 21, 23, 25], [31, 9, 2, 22, 27, 20], [8, 28, 33, 17, 10, 15], [30, 5, 34, 12, 14, 16], [4, 36, 29, 13, 18, 11]])
    elif n == 7: # المسبع
        return np.array([[22, 31, 40, 49, 2, 11, 20], [30, 39, 48, 1, 10, 19, 28], [38, 47, 7, 9, 18, 27, 29], [46, 6, 8, 17, 26, 35, 37], [5, 14, 16, 25, 34, 36, 45], [13, 15, 24, 33, 42, 44, 4], [21, 23, 32, 41, 43, 3, 12]])
    elif n == 8: # المثمن
        return np.array([[39, 47, 22, 30, 60, 52, 9, 1], [55, 63, 6, 14, 44, 36, 25, 17], [28, 20, 41, 33, 7, 15, 54, 62], [12, 4, 57, 49, 23, 31, 38, 46], [5, 13, 56, 64, 26, 18, 43, 35], [21, 29, 40, 48, 10, 2, 59, 51], [58, 50, 11, 3, 37, 45, 24, 32], [42, 34, 27, 19, 53, 61, 8, 16]])
    elif n == 9: # المتسع
        return np.array([[10, 78, 35, 26, 55, 42, 6, 71, 46], [50, 7, 66, 30, 14, 79, 43, 21, 59], [63, 38, 22, 67, 54, 2, 74, 31, 18], [64, 51, 8, 80, 28, 15, 60, 44, 19], [23, 61, 39, 3, 68, 52, 16, 75, 32], [36, 11, 76, 40, 27, 56, 47, 4, 72], [37, 24, 62, 53, 1, 69, 33, 17, 73], [77, 34, 12, 57, 41, 25, 70, 48, 5], [9, 65, 49, 13, 81, 29, 20, 58, 45]])
    elif n == 10: # المعشر
        return np.array([[100, 89, 79, 65, 53, 46, 33, 27, 12, 1], [82, 22, 68, 47, 10, 91, 58, 32, 76, 19], [77, 34, 43, 7, 11, 90, 92, 56, 69, 26], [39, 41, 2, 14, 78, 25, 88, 94, 60, 64], [44, 9, 13, 80, 66, 36, 21, 86, 95, 55], [6, 17, 30, 35, 42, 59, 67, 71, 85, 93], [57, 97, 81, 23, 38, 63, 75, 20, 3, 48], [61, 52, 98, 84, 28, 73, 16, 8, 45, 40], [24, 70, 54, 99, 83, 18, 5, 49, 31, 72], [15, 74, 37, 51, 96, 4, 50, 62, 29, 87]])
    return np.zeros((n, n))

# --- 2. محرك حساب الجمل والأرقام ---
def to_arabic_numerals(number):
    arabic_digits = "٠١٢٣٤٥٦٧٨٩"
    return "".join(arabic_digits[int(d)] for d in str(number))

def calculate_jamal(text):
    jamal_table = {'أ': 1, 'ا': 1, 'ب': 2, 'ج': 3, 'د': 4, 'ه': 5, 'و': 6, 'ز': 7, 'ح': 8, 'ط': 9, 'ي': 10, 'ك': 20, 'ل': 30, 'م': 40, 'ن': 50, 'س': 60, 'ع': 70, 'ف': 80, 'ص': 90, 'ق': 100, 'ر': 200, 'ش': 300, 'ت': 400, 'ث': 500, 'خ': 600, 'ذ': 700, 'ض': 800, 'ظ': 900, 'غ': 1000}
    text = text.replace('ة', 'ه').replace('ى', 'ي').replace('إ', 'أ').replace('آ', 'ا')
    return sum(jamal_table.get(char, 0) for char in text)

# --- 3. محرك الجبر المتدرج ---
def apply_preset_jabr(n, target):
    base_template = get_preset_template(n)
    standard_sum = np.sum(base_template[0])
    if target < standard_sum: return None, standard_sum
    diff = target - standard_sum
    quotient = diff // n
    remainder = diff % n
    final_sq = base_template + quotient
    flat = final_sq.flatten()
    start_point = (n * n) - n
    for r in range(remainder):
        if (start_point + r) < len(flat): flat[start_point + r] += 1
    return flat.reshape(n, n), standard_sum

# --- 4. واجهة العرض والتصميم (تمت إزالة الأسماء الشخصية) ---
st.set_page_config(page_title="نظام الأوفاق المتطور", layout="centered")

st.markdown("""
    <style>
    .magic-table { margin: auto; border-collapse: collapse; background: #FFF9C4; border: 3px solid #5D4037; }
    .magic-table td { border: 2px solid #5D4037 !important; text-align: center; padding: 10px; font-size: 1.5rem; font-weight: bold; color: #000000 !important; width: 60px; height: 60px; }
    .header-style { text-align: center; color: #3E2723; padding: 20px; font-weight: bold; border: 2px solid #3E2723; border-radius: 15px; background: #EFEBE9; margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<div class='header-style'>🛡️ نظام استخراج الأوفاق الهندسي</div>", unsafe_allow_html=True)

sentence = st.text_input("أدخل الكلمة أو الجملة:", value="يا فتاح")
jamal_val = calculate_jamal(sentence)

if sentence:
    st.info(f"مجموع الجمل: {to_arabic_numerals(jamal_val)} ({jamal_val})")

n = st.selectbox("اختر رتبة الوفق:", list(range(3, 11)), format_func=lambda x: f"الوفق {x}x{x}")

if st.button("توليد الوفق"):
    result, min_sum = apply_preset_jabr(n, jamal_val)
    if result is None:
        st.error(f"⚠️ العدد لا يكفي! الحد الأدنى هو {to_arabic_numerals(min_sum)}")
    else:
        st.success("تم التسكين بنجاح مع مراعاة تدرج الجبر.")
        html_tbl = "<table class='magic-table'>"
        for row in result:
            html_tbl += "<tr>"
            for cell in row:
                html_tbl += f"<td>{to_arabic_numerals(cell)}</td>"
            html_tbl += "</tr>"
        html_tbl += "</table>"
        st.markdown(html_tbl, unsafe_allow_html=True)
