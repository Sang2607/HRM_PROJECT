import pandas as pd
import streamlit as st
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents
sys.path.append(str(PROJECT_ROOT))

st.title("Upload & Join dữ liệu")
st.caption("Xử lý dữ liệu theo file")
st.markdown("""
<style>
/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #08264d 0%,
        #061d3b 100%
    ) !important;

    min-width: 225px !important;
    max-width: 225px !important;
}
/* Upload */
.upload-box {
    border: 2px dashed #d0d5dd;
    border-radius: 12px;
    padding: 30px;
    text-align: center;
    background-color: #f9fafb;
}
.table-card {
    background: #FFFFFF;
    border: 1px solid #EAECF0;
    border-radius: 12px;
    padding: 8px;
    box-shadow: 0 1px 3px rgba(16, 24, 40, 0.06);
}
/* Bo tròn góc và đổ bóng cho khung container */
    [data-testid="stVertical"] {
        background-color: #ffffff;
        border-radius: 12px !important;
        border: 1px solid #e2e8f0 !important;
        padding: 20px !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
    }
    [data-testid="stColumn"]:has(.col-tb-marker) {
        background-color: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 12px !important;
        padding: 10px !important;
        margin-top: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
    }
    .card {
        background-color: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 1rem;
    }
    
    .file-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        border: 1px solid #e5e7eb;
        border-radius: 10px;
        padding: 0.7rem 1rem;
        margin-bottom: 0.6rem;
        background: #fafafa;
    }
    .file-name {
        font-weight: 600;
        font-size: 0.92rem;
    }
    .file-size {
        color: #9ca3af;
        font-size: 0.78rem;
    }
    .file-date {
        color: #9ca3af;
        font-size: 0.78rem;
        white-space: nowrap;
    }
    .ai-box {
        background: #f4f0fb;
        border-radius: 10px;
        padding: 1rem;
        font-size: 0.88rem;
        color: #374151;
        line-height: 1.5;
    }
    div.stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }
    [data-testid="stFileUploaderFile"] {
        display: none;
    }
</style>
""", unsafe_allow_html=True)

files_path = Path("Files")
data = []
if "files_Dict" not in st.session_state:
    st.session_state.files_Dict = {}
if "hidden_files" not in st.session_state:
    st.session_state.hidden_files = set()
if files_path.exists():
    for file in files_path.iterdir():
        if file.is_file():
            # Đọc file
            if file.suffix.lower() == ".xlsx":
                df = pd.read_excel(file)
            elif file.suffix.lower() == ".csv":
                df = pd.read_csv(file)
            else:
                continue
            st.session_state.files_Dict[file.name] = df
            data.append({
                "Tên file": file.name,
                "Kích thước": f"{file.stat().st_size / 1024:.2f} KB",
            })
# Chỉ lấy những file chưa bị loại khỏi UI
data = [
    item
    for item in data
    if item["Tên file"] not in st.session_state.hidden_files
]
df_files = pd.DataFrame(data)
col1,col3,col4 = st.columns([2,2,2])
# ============================== LEFT: UPLOAD & JOIN ==========================
with col1:
    st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Kéo thả file vào đây hoặc Chọn file", type=["csv", "xlsx"]
    )
    st.caption("Hỗ trợ: CSV, Excel (Tối đa 200MB)")
    if uploaded_file is not None:
        file_path = files_path / uploaded_file.name
        # Chỉ lưu nếu file chưa tồn tại
        if not file_path.exists():
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            st.success(
                f"Đã thêm file: {uploaded_file.name}"
            )
            st.rerun()
    
    st.subheader("📁 Danh sách file")
    for _, row in df_files.iterrows():
        cl1, cl2, cl3 = st.columns([4, 2, 1])
        with cl1:
            st.write(row["Tên file"])
        with cl2:
            st.write(row["Kích thước"])
        with cl3:
            if st.button(
                "X",
                key=f"delete_{row['Tên file']}"
            ):
                st.session_state.hidden_files.add(row["Tên file"])
                st.rerun()
 
# with col2:
#     st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    
files_Dict = st.session_state.files_Dict
visible_files = {
    key: df
    for key, df in files_Dict.items()
    if key not in st.session_state.hidden_files
}
files_list = list(visible_files.items())

if len(files_list) >= 1:

    first_key, first_df = files_list[0]

    with col3:
        st.markdown(
            '<span class="col-tb-marker"></span>',
            unsafe_allow_html=True
        )

        st.subheader(f"File: {first_key}")

        st.dataframe(
            first_df,
            use_container_width=True,
            hide_index=True
        )
else:
    with col3:
        st.markdown('<span class="col-tb-marker"></span>',unsafe_allow_html=True)
        st.info("📂 Không còn file nào.")

if len(files_list) >= 2:
    second_key, second_df = files_list[1]
    with col4:
        st.markdown(
            '<span class="col-tb-marker"></span>',
            unsafe_allow_html=True
        )
        st.subheader(f"File: {second_key}")
        st.dataframe(
            second_df,
            use_container_width=True,
            hide_index=True
        )
else:
    with col4:
        st.markdown('<span class="col-tb-marker"></span>',unsafe_allow_html=True)
        st.info("📂 Không còn file nào.")




if "join_configs" not in st.session_state:
    st.session_state.join_configs = []
if "join_results" not in st.session_state:
    st.session_state.join_results = []

table_names = list(files_Dict.keys())
def join_tables(df1,df2,key1,key2,how="left"):
    return df1.merge(
        df2,
        left_on=key1,
        right_on=key2,
        how=how,
        suffixes=("_1", "_2")
    )

st.subheader("🔗 Join dữ liệu")
for index, config in enumerate(st.session_state.join_configs):
    col1, col2, col3, col4, col5 = st.columns(
        [2, 2, 2, 2, 1]
    )
    with col1:
        st.markdown('<span class="col-tb-marker"></span>',unsafe_allow_html=True)
        table1 = st.selectbox(
            "Table 1",
            table_names,
            key=f"table1_{index}"
        )
    with col2:
        st.markdown('<span class="col-tb-marker"></span>',unsafe_allow_html=True)
        table2_options = [
            x for x in table_names
            if x != table1
        ]
        table2 = st.selectbox(
            "Table 2",
            table2_options,
            key=f"table2_{index}"
        )
    with col3:
        st.markdown('<span class="col-tb-marker"></span>',unsafe_allow_html=True)
        df1 = files_Dict[table1]
        key1 = st.selectbox(
            "Cột Table 1",
            df1.columns.tolist(),
            key=f"key1_{index}"
        )

    with col4:
        st.markdown('<span class="col-tb-marker"></span>',unsafe_allow_html=True)
        df2 = files_Dict[table2]
        key2 = st.selectbox(
            "Cột Table 2",
            df2.columns.tolist(),
            key=f"key2_{index}"
        )
    with col5:
        st.markdown('<span class="col-tb-marker"></span>',unsafe_allow_html=True)
        st.write("Chức năng")
        if st.button(
            "🔗 Xuất",
            key=f"join_{index}",
            help="Join 2 bảng"
        ):
            result = join_tables(df1,df2,key1,key2)
            st.session_state.join_results.append({
                "table1": table1,
                "table2": table2,
                "key1": key1,
                "key2": key2,
                "data": result
            })
            new_table_name = f"{table1} join {table2}"
            files_Dict[new_table_name] = result
            st.session_state.join_configs.append({})
            st.rerun()


# =========================================================
# LẦN ĐẦU TIÊN
# =========================================================

if len(st.session_state.join_configs) == 0:
    st.session_state.join_configs.append({})
    st.rerun()
if st.session_state.join_results:
    st.divider()
    st.subheader("📊 Kết quả Join")
    for index, result in enumerate(
        st.session_state.join_results,
        start=1
    ):
        st.markdown(
            f"""
            **Join {index}:**
            `{result["table1"]}` 
            → `{result["key1"]}` 
            ↔ `{result["key2"]}` 
            ← `{result["table2"]}`
            """
        )
        st.dataframe(
            result["data"],
            use_container_width=True,
            hide_index=True
        )



st.subheader("🤖 AI Assistant")
import runpy, tempfile, os, pickle
from openai import OpenAI
with open("openai_key.txt") as f:
    my_api_key = f.read().strip()
client = OpenAI(api_key=my_api_key)
if client:
    st.success("API Key đã đọc thành công")
else:
    st.error("API Key đang trống")

valueSelect = st.selectbox(
            "Chọn bảng",
            table_names,
            key=f"tableAI"
        )


df = files_Dict[valueSelect]
st.title("Clean Data with AI")

st.subheader("Current Working Data Preview")
st.dataframe(df.head())

if "history" not in st.session_state:
    st.session_state.history = []

user_prompt = st.text_area(
    "Mô tả cách bạn muốn làm sạch dữ liệu "
    "(ví dụ: xóa giá trị null, đổi tên cột, xóa cột...)",
    height=100
)
if "latest_code" not in st.session_state:
    st.session_state.latest_code = ""

if st.button("Generate Cleaning Code"):
    if not user_prompt.strip():
        st.warning("Please describe a cleaning action before sending.")
    else:
        st.session_state.history.append(("You", user_prompt))
        with st.spinner("Generating cleaning code…"):
            try:
                st.write(client.chat.completions)
                resp = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": (
                            "You are a Python data engineer. "
                            "Given df (a pandas DataFrame), output only a Python code block "
                            "that transforms df according to the user's request and reassigns to df."
                        )},
                        {"role": "user", "content": user_prompt}
                    ]
                )
                def clean_ai_code(raw_code):
                    code = raw_code.strip()
                    if code.startswith("```"):
                        parts = code.split("```")
                        code = "".join(parts[1:])
                    code_lines = code.splitlines()
                    code_lines = [line for line in code_lines if line.strip().lower() != "python"]
                    clean_code = "\n".join(code_lines).strip()
                    return clean_code
                raw_code = resp.choices[0].message.content
                clean_answer = clean_ai_code(raw_code)
                st.subheader("AI‑Generated Cleaning Code")
                st.code(clean_answer, language="python")
                st.session_state.latest_code = clean_answer
                st.session_state.history.append(("Bot", "Cleaning code generated successfully. Use the button below to apply and save it if you wish."))
            except Exception as e:
                st.error(f"AI error: {e}")
                st.session_state.history.append(("Bot", f"Error: {e}"))
                st.error(type(e).__name__)
                st.error(str(e))

if st.session_state.latest_code:
    if st.button("Apply & Save Cleaning Change"):
        temp_path = None

        try:
            with open("cleaned_data_final.pkl", "wb") as f:
                pickle.dump(df, f)

            chapter_4_path = os.path.join(
                os.path.dirname(os.getcwd()),
                "Chapter_4",
                "cleaned_data_final.pkl"
            )

            os.makedirs(
                os.path.dirname(chapter_4_path),
                exist_ok=True
            )

            with open(chapter_4_path, "wb") as f:
                pickle.dump(df, f)

            temp_code = f"""
import pickle
import os

# Load existing dataframe
with open("cleaned_data_final.pkl", "rb") as f:
    df = pickle.load(f)

# AI-generated cleaning code
{st.session_state.latest_code}

# Save updated dataframe back to current folder
with open("cleaned_data_final.pkl", "wb") as f:
    pickle.dump(df, f)

# Save updated dataframe to Chapter_4 folder one level up
chapter_4_path = os.path.join(
    os.path.dirname(os.getcwd()),
    "Chapter_4",
    "cleaned_data_final.pkl"
)

os.makedirs(
    os.path.dirname(chapter_4_path),
    exist_ok=True
)

with open(chapter_4_path, "wb") as f:
    pickle.dump(df, f)
"""

            with tempfile.NamedTemporaryFile(
                mode="w",
                suffix=".py",
                delete=False,
                encoding="utf-8"
            ) as tmp:

                tmp.write(temp_code)
                temp_path = tmp.name

            # IMPORTANT:
            # The temporary file is CLOSED here
            # before runpy tries to execute it.

            # --------------------------------------------------
            # 5. Run AI-generated Python code
            # --------------------------------------------------
            runpy.run_path(temp_path)

            # --------------------------------------------------
            # 6. Delete temporary Python file
            # --------------------------------------------------
            if os.path.exists(temp_path):
                os.remove(temp_path)

            temp_path = None

            # --------------------------------------------------
            # 7. Load updated dataframe
            # --------------------------------------------------
            with open("cleaned_data_final.pkl", "rb") as f:
                df = pickle.load(f)

            st.success(
                "Cleaning applied and saved successfully!"
            )
            st.dataframe(df.head())
            st.session_state.latest_code = ""

            st.session_state.history.append(
                (
                    "Bot",
                    "Cleaning code applied and changes saved."
                )
            )

        except Exception as e:

            st.error(
                f"Error applying cleaning code: {type(e).__name__}: {e}"
            )

            st.exception(e)
            st.session_state.history.append(
                (
                    "Bot",
                    f"Error: {type(e).__name__}: {e}"
                )
            )

        finally:
            # --------------------------------------------------
            # Safety cleanup
            # --------------------------------------------------
            if temp_path and os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except Exception:
                    pass

csv = df.to_csv(index=False)

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="cleaned_data_final.csv",
    mime="text/csv"
)
#Add chat window to display messages
st.markdown("Cleaning History")
#Loop through the chat history stored in session state and display each message
for who, msg in st.session_state.history:
    #Check if message is from user and display it
    if who == "You":
        st.write(f"**You:** {msg}")
    #Otherwise display assistant's response as info box
    else:
        st.info(f"**Bot:** {msg}")