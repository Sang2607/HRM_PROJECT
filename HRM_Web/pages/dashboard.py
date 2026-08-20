import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
from Services.EmployeeService import EmployeeService
from Services.DepartmentService import DepartmentService
from Services.DepartmentRoleService import DepartmentRoleService
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents
sys.path.append(str(PROJECT_ROOT))
files_path = Path("Files")
total_files = len(list(files_path.iterdir()))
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

/* Metric card */
.metric-card {
    background-color: #ffffff;
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    border: 1px solid #eaecf0;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.metric-info {
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
.metric-title {
    color: #64748b;
    font-size: 14px;
    font-weight: 500;
}

.metric-value {
    font-size: 26px;
    font-weight: bold;
    color: #0f172a;
}

.metric-sub.sub-green {
    color: #16a34a;
    font-size: 12px;
    font-weight: 600;
}
.metric-icon-box {
   width: 80px !important;
    height: 80px !important;
    min-width: 56px !important;
    min-height: 56px !important;
    background-color: #eff6ff;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0; /* Giúp khung không bị móp khi thu nhỏ màn hình */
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
    .card h3 {
        margin-top: 0;
        margin-bottom: 1rem;
        font-size: 1.05rem;
        font-weight: 700;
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
</style>
""", unsafe_allow_html=True)
# CALL API
EmployeesGetAll = EmployeeService.get_all()
DepartmentGetAll = DepartmentService.get_all()
DepartmentRoleGetAll = DepartmentRoleService.get_all()
#DataFrame
df_employees = pd.DataFrame(EmployeesGetAll)
df_depts = pd.DataFrame(DepartmentGetAll)
data_depts = df_depts.copy()
df_Role = pd.DataFrame(DepartmentRoleGetAll)
data_Role = df_depts.copy()
#merge data
EmpJoinRole =pd.merge(
    df_employees,
    df_Role[["id","department_code","role_name"]],
    left_on="role_id",
    right_on="id",
    how="left",
    suffixes=("_employee", "_role")
)
df_employees =pd.merge(
    EmpJoinRole,
    df_depts[["department_code","department_name"]],
    left_on="department_code",
    right_on="department_code",
    how="left",
    suffixes=("_employee", "_department")
)

st.set_page_config(
    page_title="Trang chủ",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# HEADER & BREADCRUMB
# -----------------------------------------------------------------------------
st.title("Trang chủ")
st.write("")

# -----------------------------------------------------------------------------
# HÀNG 1: 4 THẺ METRICS (KPIs)
# -----------------------------------------------------------------------------
m1, m2, m3, m4 = st.columns(4)

# -----------------------------------------------------------------------------
# metric: Nhân viên
# -----------------------------------------------------------------------------
# Ngày hiện tại
today = pd.Timestamp.today().normalize()

# Đầu tháng hiện tại
start_current_month = today.replace(day=1)

# Đầu tháng trước
start_previous_month = start_current_month - pd.DateOffset(months=1)

# Đầu tháng hiện tại
start_current_month = pd.Timestamp(start_current_month)


# 1. Tổng số nhân viên
total_employees = len(df_employees)

# 2. Chuẩn hóa ngày
df_employees["hire_date"] = pd.to_datetime(
    df_employees["hire_date"],
    errors="coerce"
)
df_employees["termination_date"] = pd.to_datetime(
    df_employees["termination_date"],
    errors="coerce"
)


# 3. Nhân viên tuyển mới trong tháng hiện tại
new_employees = (
    (df_employees["hire_date"] >= start_current_month)
    & (df_employees["hire_date"] <= today)
).sum()

# 4. Nhân viên nghỉ việc trong tháng hiện tại
terminated_employees = (
    (df_employees["termination_date"] >= start_current_month)
    & (df_employees["termination_date"] <= today)
).sum()

# 5. Biến động nhân sự
employee_change = new_employees - terminated_employees
if employee_change > 0:
    employee_change_text = f"+{employee_change} nhân viên so với tháng trước"
elif employee_change < 0:
    employee_change_text = f"{employee_change} nhân viên so với tháng trước"
else:
    employee_change_text = "Số lượng nhân viên không thay đổi"
with m1:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-info">
                <div class="metric-title">Nhân viên</div>
                <div class="metric-value">{total_employees}</div>
                <div class="metric-sub sub-green">{employee_change_text}</div>
            </div>
            <div class="metric-icon-box">
                <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path>
                    <circle cx="9" cy="7" r="4"></circle>
                    <path d="M22 21v-2a4 4 0 0 0-3-3.87"></path>
                    <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                </svg>
            </div>
        </div>
        
    """,
        unsafe_allow_html=True,
    )
# -----------------------------------------------------------------------------
# metric: Phòng ban
# -----------------------------------------------------------------------------
total_depts = len(df_depts)
DataCp = df_depts.copy()
Total_deptsActive = len(
    DataCp[DataCp["is_active"] == 1]
)
with m2:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-info">
                <div class="metric-title">Phòng ban</div>
                <div class="metric-value">{total_depts}</div>
                <div class="metric-sub sub-green">Đang hoạt động: {Total_deptsActive}</div>
            </div>
            <div class="metric-icon-box">
                <div style="background-color: #f0fdf4; padding: 12px; border-radius: 12px; display: inline-flex; align-items: center; justify-content: center;">
                    <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#16a34a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="4" y="2" width="16" height="20" rx="2" ry="2"></rect>
                        <path d="M9 22v-4h6v4"></path>
                        <line x1="8" y1="6" x2="10" y2="6"></line>
                        <line x1="14" y1="6" x2="16" y2="6"></line>
                        <line x1="8" y1="10" x2="10" y2="10"></line>
                        <line x1="14" y1="10" x2="16" y2="10"></line>
                        <line x1="8" y1="14" x2="10" y2="14"></line>
                        <line x1="14" y1="14" x2="16" y2="14"></line>
                    </svg>
                </div>
            </div>
        </div>
    """,
        unsafe_allow_html=True,
    )

with m3:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-info">
                <div class="metric-title">Tệp dữ liệu</div>
                <div class="metric-value">{total_files}</div>
                <div class="metric-sub sub-green">+3 tệp mới</div>
            </div>
            <div class="metric-icon-box">
                <div style="background-color: #faf5ff; padding: 12px; border-radius: 12px; display: inline-flex; align-items: center; justify-content: center;">
                <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#9333ea" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"></path>
                    <polyline points="14 2 14 8 20 8"></polyline>
                    <line x1="16" y1="13" x2="8" y2="13"></line>
                    <line x1="16" y1="17" x2="8" y2="17"></line>
                </svg>
            </div>
            </div>
        </div>
    """,
        unsafe_allow_html=True,
    )

with m4:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-info">
                <div class="metric-title">Biểu đồ</div>
                <div class="metric-value">4</div>
                <div class="metric-sub sub-green">+4 biểu đồ phân tích mới</div>
            </div>
            <div class="metric-icon-box">
                <div style="background-color: #fff7ed; padding: 12px; border-radius: 12px; display: inline-flex; align-items: center; justify-content: center;">
                    <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#ea580c" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline>
                        <polyline points="17 6 23 6 23 12"></polyline>
                    </svg>
                </div>
            </div>
            </div>
        </div>
    """,
        unsafe_allow_html=True,
    )
# -----------------------------------------------------------------------------
# HÀNG 2: BẢNG NHÂN VIÊN & BẢNG PHÒNG BAN & Role(3 CỘT)
# -----------------------------------------------------------------------------
col_tb1, col_tb2,col_tb3 = st.columns([2, 1, 1])

# --- BẢNG 1: DS nhân viên ---
with col_tb1:
    # Đặt 1 marker đánh dấu để CSS nhận diện chính xác container này
    st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    st.subheader("Danh sách nhân viên")

    # Bộ lọc & Nút thêm
    search_name = st.text_input(
            "Tìm kiếm",
            placeholder="Tìm theo tên nhân viên...",
            label_visibility="collapsed",
            key="s_nv",
        )

    # Dữ liệu mẫu Nhân viên
    if search_name:
        df_employees = df_employees[
            df_employees["name"]
            .astype(str)
            .str.contains(search_name, case=False, na=False)
        ]
    df_employees["status_id"] = df_employees.apply(
        lambda row: (
            "🟠 Nghỉ việc"
            if pd.notna(row.get("termination_date"))
            else "🟢 Hoạt động"
            if row["status_id"] == 1
            else "🟠 Tạm nghỉ"
        ),
        axis=1
    )
    display_columns_emp = [
        "name",
        "gender",
        "date_of_birth",
        "salary",
        "hire_date",
        "termination_date",
        "education_level",
        "department_name",
        "role_name",
        "status_id",
    ]
    df_employees["salary"] = df_employees["salary"].map("{:,.0f}".format)
    df_employees["hire_date"] = pd.to_datetime(
    df_employees["hire_date"],
        errors="coerce"
        ).dt.strftime("%d/%m/%Y")

    df_employees["date_of_birth"] = pd.to_datetime(
        df_employees["date_of_birth"],
        errors="coerce"
    ).dt.strftime("%d/%m/%Y")

    df_employees["termination_date"] = pd.to_datetime(
        df_employees["termination_date"],
        errors="coerce"
    ).dt.strftime("%d/%m/%Y")
    st.dataframe(
    df_employees[display_columns_emp],
    use_container_width=True,
    hide_index=True,
)
# --- BẢNG 2: DS phòng ban ---
with col_tb2:
    st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    st.subheader("Danh sách phòng ban")
    # Bộ lọc & Nút thêm
    f1_pb, f2_pb = st.columns([3, 2])
    with f1_pb:
        search_Department = st.text_input(
            "Tìm kiếm phòng ban",
            placeholder="Tìm kiếm phòng ban...",
            label_visibility="collapsed",
            key="s_pb",
        )
    with f2_pb:
        DepartmentIsActive = st.selectbox(
            "Trạng thái",
            ["Tất cả","Hoạt động", "Tạm dừng"],
            label_visibility="collapsed",
            key="st_pb",
        )
    if search_Department:
        data_depts = data_depts[
            data_depts["department_name"]
            .astype(str)
            .str.contains(
                search_Department,
                case=False,
                na=False
            )
        ]
    match DepartmentIsActive:
        case "Hoạt động":
            data_depts = data_depts[
                data_depts["is_active"] == 1
            ]

        case "Tạm dừng":
            data_depts = data_depts[
                data_depts["is_active"] != 1
            ]

        case _:
            pass

    display_columns_depts = [
        "department_code",
        "department_name",
        "is_active",
    ]
    data_depts["is_active"] = data_depts.apply(
        lambda row: (
            "🟢 Hoạt động"
            if row["is_active"] == 1
            else "🟠 Không hoạt động"
        ),
        axis=1
    )
    st.dataframe(data_depts[display_columns_depts], use_container_width=True, hide_index=True)
# --- BẢNG 3: DS chức vụ ---
with col_tb3:
    st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    st.subheader("Danh sách chức vụ")
    f1_pb, f2_pb = st.columns([3, 2])
    ListRoleCode = df_Role[["department_code"]].drop_duplicates()
    ListRoleCode = pd.concat([
        pd.DataFrame({"department_code": ["Tất cả"]}),
        ListRoleCode
        ], ignore_index=True)
    with f1_pb:
        RoleSelectBox = st.selectbox(
            "Role_Code",
            ListRoleCode,
            label_visibility="collapsed",
            key="st_roleN",
        )
    with f2_pb:
        search_RoleName = st.text_input(
            "Tìm kiếm chức vụ",
            placeholder="Tìm kiếm tên chức vụ...",
            label_visibility="collapsed",
            key="s_roleN",
        )
    if RoleSelectBox == "Tất cả":
        data_Role = df_Role.copy()
    else:
        data_Role = df_Role[
                    df_Role["department_code"] == RoleSelectBox
                ]
    if search_RoleName:
        data_Role = data_Role[
            data_Role["role_name"]
            .astype(str)
            .str.contains(
                search_RoleName,
                case=False,
                na=False
            )
        ]
    display_columns_roles = [
        "department_code",
        "role_name",
        "description",
    ]
    st.dataframe(data_Role[display_columns_roles], use_container_width=True, hide_index=True)
st.write("")



st.markdown("### Biểu đồ & Phân tích")
 
chart_row1_col1, chart_row1_col2 = st.columns(2)

# ---- Pie chart: Nhân viên theo phòng ban ----
with chart_row1_col1:
    st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    # st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### Nhân viên theo phòng ban")

    df_department = (
        df_employees
        .groupby("department_name")
        .size()
        .reset_index(name="Số lượng")
    )

    df_department["Phòng ban"] = (
        df_department["department_name"]
        + " (" + df_department["Số lượng"].astype(str) + ")"
    )
    fig_pie = px.pie(
        df_department, names="Phòng ban", values="Số lượng", hole=0,
    )
    fig_pie.update_traces(textinfo="percent", textfont_size=12)
    
    st.plotly_chart(fig_pie, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

# ---- Line chart: Xu hướng tuyển dụng ----
with chart_row1_col2:
    st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    st.markdown("#### Xu hướng tuyển dụng")
    df_employees["hire_date"] = pd.to_datetime(
        df_employees["hire_date"],
        errors="coerce"
    )

    df_employees["termination_date"] = pd.to_datetime(
        df_employees["termination_date"],
        errors="coerce"
    )
    df_hiring = (
        df_employees
        .dropna(subset=["hire_date"])
        .assign(Năm=lambda df: df["hire_date"].dt.year)
        .groupby("Năm")
        .size()
        .reset_index(name="Tuyển dụng")
    )

    df_termination = (
        df_employees
        .dropna(subset=["termination_date"])
        .assign(Năm=lambda df: df["termination_date"].dt.year)
        .groupby("Năm")
        .size()
        .reset_index(name="Nghỉ việc")
    )

    df_trend = pd.merge(
        df_hiring,
        df_termination,
        on="Năm",
        how="outer"
    ).fillna(0)

    df_trend = df_trend.sort_values("Năm")

    # =========================
    # CHART
    # =========================

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df_trend["Năm"],
            y=df_trend["Tuyển dụng"],
            mode="lines+markers",
            name="Tuyển dụng"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df_trend["Năm"],
            y=df_trend["Nghỉ việc"],
            mode="lines+markers",
            name="Nghỉ việc",
            line=dict(color="red")
        )
    )

    fig.update_layout(
        xaxis_title="Thời gian",
        yaxis_title="Số lượng nhân viên",
        hovermode="x unified",
        legend_title="Chỉ tiêu"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

chart_row2_col1, chart_row2_col2 = st.columns(2)

# ---- Bar chart: Phân bố độ tuổi ----
with chart_row2_col1:
    st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    st.markdown("#### Phân bố độ tuổi")
    df_employees["date_of_birth"] = pd.to_datetime(
        df_employees["date_of_birth"],
        errors="coerce"
    )
    today = pd.Timestamp.today()
    df_employees["age"] = (
        today.year - df_employees["date_of_birth"].dt.year
        - (
            (today.month < df_employees["date_of_birth"].dt.month)
            | (
                (today.month == df_employees["date_of_birth"].dt.month)
                & (today.day < df_employees["date_of_birth"].dt.day)
            )
        )
    )
    # Đếm số nhân viên theo tuổi
    age_data = (
        df_employees["age"]
        .value_counts()
        .sort_index()
        .reset_index()
    )
    bins = [0, 24, 29, 34, 39, 44, 49, 100]

    labels = [
        "< 25",
        "25 - 29",
        "30 - 34",
        "35 - 39",
        "40 - 44",
        "45 - 49",
        "50+"
    ]

    df_employees["age_group"] = pd.cut(
        df_employees["age"],
        bins=bins,
        labels=labels
    )

    age_group_data = (
        df_employees["age_group"]
        .value_counts()
        .reindex(labels)
        .fillna(0)
        .reset_index()
    )

    age_group_data.columns = [
        "age_group",
        "employee_count"
    ]

    fig = px.bar(
        age_group_data,
        x="age_group",
        y="employee_count",
        title="Phân bố nhân viên theo nhóm tuổi",
        labels={
            "age_group": "Nhóm tuổi",
            "employee_count": "Số nhân viên"
        },
        text="employee_count"
    )

    fig.update_layout(
        height=400,
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ---- AI Analysis box ----
with chart_row2_col2:
    st.markdown('<span class="col-tb-marker"></span>', unsafe_allow_html=True)
    df_chart = df_employees[
        ["salary", "experience_years", "name","gender"]
    ].dropna()
    df_chart["salary"] = (
        df_chart["salary"]
        .astype(str)
        .str.replace(",", "", regex=False)
    )
    df_chart["salary"] = pd.to_numeric(
        df_chart["salary"],
        errors="coerce"
    )
    fig = px.scatter(
        df_chart,
        x="salary",
        y="experience_years",
        trendline="ols",
        title="Mối quan hệ giữa mức lương và kinh nghiệm",
        labels={
            "salary": "Lương",
            "experience_years": "kinh nhiệm"
        },
        hover_name="name"
    )
    fig.update_layout(
        height=450,
        margin=dict(l=20, r=20, t=60, b=20),
        plot_bgcolor="white",
        paper_bgcolor="white",
    )

    fig.update_traces(
        marker=dict(
            size=7,
            opacity=0.85
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        key="salary_experience_scatter"
    )

chart_row3_col1, chart_row3_col2 = st.columns(2)
with chart_row3_col1:
    fig, ax = plt.subplots(figsize=(8, 5))
    dataEmpChar = df_employees.copy()
    dataEmpChar["salary"] = (
        dataEmpChar["salary"]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.replace(".", "", regex=False)
        .str.replace("VND", "", regex=False)
        .str.strip()
    )
    dataEmpChar["salary"] = pd.to_numeric(
        dataEmpChar["salary"],
        errors="coerce"
    )

    dataEmpChar = dataEmpChar.dropna(
        subset=["salary", "gender"]
    )
    dataEmpChar["salary"] = dataEmpChar["salary"] / 1_000_000
    sns.boxenplot(
        data=dataEmpChar,
        x="gender",
        y="salary",
        hue="gender",
        palette="colorblind",
        legend=False,
        ax=ax
    )
    ax.set_title("Lương theo giới tính")
    ax.set_xlabel("Giới tính")
    ax.set_ylabel("Lương (Million VND)")
    st.pyplot(fig)

