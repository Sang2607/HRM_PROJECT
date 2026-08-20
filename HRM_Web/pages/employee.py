import streamlit as st
import pandas as pd
import sys

from pathlib import Path
from datetime import date
from decimal import Decimal

PROJECT_ROOT = Path(__file__).resolve().parents
sys.path.append(str(PROJECT_ROOT))

from Models.EmployeeModel.EmployeeVwModel import EmployeeVwModel
from Models.EmployeeModel.EmployeeCreateModel import EmployeeCreate
from Services.EmployeeService import EmployeeService
from Services.DepartmentService import DepartmentService

DataDepartment = DepartmentService.get_all()
print(DataDepartment)

st.set_page_config(
    page_title="Danh sách nhân viên",
    page_icon="👨‍💼",
    layout="wide"
)
@st.dialog(
    "Thêm nhân viên",
    width="large"
)
def add_dialog():
    st.markdown(
        """
        <div style="
            color:#6b7280;
            font-size:14px;
            margin-bottom:15px;
        ">
            Nhập thông tin nhân viên mới
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("add_employee"):

        # ====================================================
        # PERSONAL INFORMATION
        # ====================================================

        st.markdown(
            '<div class="section-title">👤 Thông tin cá nhân</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input(
                "Họ tên *",
                placeholder="Nguyễn Văn A"
            )

            email = st.text_input(
                "Email",
                placeholder="example@gmail.com"
            )

            gender = st.selectbox(
                "Giới tính",
                [
                    "",
                    "Nam",
                    "Nữ",
                    "Khác"
                ]
            )

        with col2:

            date_of_birth = st.date_input(
                "Ngày sinh",
                value=None,
                format="DD/MM/YYYY"
            )

            education_level = st.selectbox(
                "Trình độ học vấn",
                [
                    "",
                    "THPT",
                    "Trung cấp",
                    "Cao đẳng",
                    "Đại học",
                    "Thạc sĩ",
                    "Tiến sĩ"
                ]
            )

            experience_years = st.number_input(
                "Số năm kinh nghiệm",
                min_value=0,
                value=0,
                step=1
            )


        st.divider()


        # ====================================================
        # JOB INFORMATION
        # ====================================================

        st.markdown(
            '<div class="section-title">💼 Thông tin công việc</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            role_id = st.number_input(
                "Mã chức vụ",
                min_value=0,
                value=0,
                step=1
            )

            status_id = st.number_input(
                "Mã trạng thái",
                min_value=0,
                value=0,
                step=1
            )

            hire_date = st.date_input(
                "Ngày vào làm",
                format="DD/MM/YYYY"
            )

        with col2:

            salary = st.number_input(
                "Lương *",
                min_value=0.0,
                value=0.0,
                step=100000.0,
                format="%.0f"
            )

            termination_date = st.date_input(
                "Ngày chấm dứt",
                value=None,
                format="DD/MM/YYYY"
            )

            is_active = st.checkbox(
                "Đang hoạt động",
                value=True
            )


        st.divider()


        # ====================================================
        # FOOTER
        # ====================================================

        col1, col2 = st.columns([8, 1])

        with col2:

            submit = st.form_submit_button(
                "💾 Lưu",
            )


    # ========================================================
    # SUBMIT
    # ========================================================

    if submit:

        if not name.strip():

            st.error(
                "Vui lòng nhập họ tên."
            )

            return


        if salary <= 0:

            st.error(
                "Lương phải lớn hơn 0."
            )

            return


        try:

            employee = {

                "name": name.strip(),

                "email": (
                    email.strip()
                    if email.strip()
                    else None
                ),

                "role_id": (
                    role_id
                    if role_id > 0
                    else None
                ),

                "gender": (
                    gender
                    if gender
                    else None
                ),

                "date_of_birth": date_of_birth,

                "hire_date": hire_date,

                "termination_date": termination_date,

                "salary": Decimal(
                    str(salary)
                ),

                "status_id": (
                    status_id
                    if status_id > 0
                    else None
                ),

                "is_active": is_active,

                "experience_years": (
                    experience_years
                ),

                "education_level": (
                    education_level
                    if education_level
                    else None
                )
            }


            result = EmployeeService.create(
                employee
            )


            if result:

                st.success(
                    "Thêm nhân viên thành công!"
                )

                st.rerun()

            else:

                st.error(
                    "Không thể thêm nhân viên."
                )


        except Exception as e:

            st.error(
                f"Lỗi khi thêm nhân viên: {e}"
            )

# ============================================================
# UI
# ============================================================
st.markdown("""
<style>

/* Khoảng cách phía trên nút để ngang với input */
.button-label {
    height: 28px;
}

/* Style chung cho 2 button */
div.stButton > button,
div.stFormSubmitButton > button {
    height: 40px !important;
    min-height: 40px !important;
    border-radius: 8px !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    transition: all 0.2s ease;
}

/* Nút tìm kiếm */
div.stFormSubmitButton > button[kind="primary"] {
    border: none !important;
}

/* Nút thêm nhân viên */
div.stFormSubmitButton > button:not([kind="primary"]) {
    background-color: white !important;
    border: 1px solid #D0D5DD !important;
    color: #344054 !important;
}

/* Hover nút thêm */
div.stFormSubmitButton > button:not([kind="primary"]):hover {
    border-color: #98A2B3 !important;
    background-color: #F9FAFB !important;
}

/* Hover nút tìm kiếm */
div.stFormSubmitButton > button[kind="primary"]:hover {
    filter: brightness(0.95);
}

/* Không để button bị sát đáy */
div.stFormSubmitButton {
    margin-top: 0 !important;
}

</style>
""", unsafe_allow_html=True)
header_col1, header_col2 = st.columns([7, 1])
st.title("Danh sách nhân viên")
st.caption("Quản lý thông tin nhân viên, chức vụ và trạng thái làm việc")

st.markdown(
    '<div class="section-title">🔎 Bộ lọc</div>',
    unsafe_allow_html=True
)

with st.form("employee_filter"):

    col1, col2, col3, col4 = st.columns([2, 2, 1, 1])

    with col1:
        department = st.text_input(
            "Phòng ban",
            placeholder="Nhập phòng ban..."
        )
    with col2:
        fullname = st.text_input(
            "Họ tên",
            placeholder="Nhập tên nhân viên..."
        )

    with col3:
        st.markdown('<div class="button-label">&nbsp;</div>', unsafe_allow_html=True)
        submit = st.form_submit_button(
            "🔍  Tìm kiếm",
            type="primary",
            use_container_width=True
        )
    with col4:
        st.markdown('<div class="button-label">&nbsp;</div>', unsafe_allow_html=True)

        add_employee = st.form_submit_button(
            "＋  Thêm nhân viên",
            use_container_width=True
        )
        if add_employee:
            add_dialog()


DataSource = []

df = pd.DataFrame(
    columns=EmployeeVwModel.display.keys()
)
if submit:
    param = {
        "department": department,
        "name": fullname
    }
    try:

        DataSource = EmployeeService.get_by_object(param)
        if len(DataSource) > 0:
            df = pd.DataFrame(DataSource)
        else:

            st.info(
                "Không tìm thấy nhân viên phù hợp."
            )
    except Exception as e:

        st.error(
            f"Lỗi khi tải dữ liệu: {e}"
        )


grid_col1, grid_col2 = st.columns([7, 1])

with grid_col1:

    st.markdown(
        '<div class="section-title">📋 Danh sách nhân viên</div>',
        unsafe_allow_html=True
    )

with grid_col2:

    st.caption(
        f"{len(df)} nhân viên"
    )


# ============================================================
# GRID
# ============================================================

st.dataframe(
    df,
    column_config={
        "id": st.column_config.NumberColumn(
            "Mã",
            width="small"
        ),

        "name": st.column_config.TextColumn(
            "Họ tên",
            width="medium"
        ),

        "email": st.column_config.TextColumn(
            "Email",
            width="large"
        ),

        "role_id": st.column_config.NumberColumn(
            "Chức vụ",
            width="small"
        ),

        "gender": st.column_config.TextColumn(
            "Giới tính",
            width="small"
        ),

        "date_of_birth": st.column_config.DateColumn(
            "Ngày sinh",
            format="DD/MM/YYYY"
        ),

        "hire_date": st.column_config.DateColumn(
            "Ngày vào làm",
            format="DD/MM/YYYY"
        ),

        "termination_date": st.column_config.DateColumn(
            "Ngày nghỉ",
            format="DD/MM/YYYY"
        ),

        "salary": st.column_config.NumberColumn(
            "Lương",
            format="localized",
            width=150
        ),

        "status_id": st.column_config.NumberColumn(
            "Trạng thái",
            width="small"
        ),

        "is_active": st.column_config.CheckboxColumn(
            "Hoạt động"
        ),

        "experience_years": st.column_config.NumberColumn(
            "Kinh nghiệm",
            format="%d năm"
        ),

        "education_level": st.column_config.TextColumn(
            "Trình độ",
            width="medium"
        )
    },

    hide_index=True,

    use_container_width=True,

    height=500
)



