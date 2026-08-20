import streamlit as st
from launchSettings import applicationUrl
# =========================================================
# CSS
# =========================================================
st.markdown(
    """
    <style>
 .custom-menu {
    width: 100%;
}

/* Menu cha */
.menu-title {
    display: flex;
    align-items: center;
    gap: 10px;

    padding: 10px 12px;

    color: #101828;
    font-size: 15px;
    font-weight: 600;

    border-radius: 8px;
}

/* Menu con */
.menu-children {
    margin-left: 18px;
    padding-left: 12px;

    border-left: 1px solid #D0D5DD;
}

.menu-children a {
    display: flex;
    align-items: center;
    gap: 8px;

    padding: 8px 10px;

    color: #667085;
    text-decoration: none;

    font-size: 14px;

    border-radius: 6px;
}

.menu-children a:hover {
    background: #F2F4F7;
    color: #174B8A;
}

/* Menu cấp 1 */
.menu-item {
    display: flex;
    align-items: center;
    gap: 10px;

    padding: 10px 12px;
    margin-top: 5px;

    color: #101828;
    text-decoration: none;

    font-size: 15px;
    font-weight: 600;

    border-radius: 8px;
}

.menu-item:hover {
    background: #F2F4F7;
    color: #174B8A;
}

.material-symbols-outlined {
    font-size: 20px;
}

.menu-children .material-symbols-outlined {
    font-size: 18px;
}
    
    /* =====================================================
       GLOBAL APP
       ===================================================== */
    .stApp {
        background-color: #F8FAFC !important;
    }
    [data-testid="stHeading"] h1 {
        color: #101828 !important;
        font-size: 32px !important;
        font-weight: 700 !important;
        margin-bottom: 2px !important;
        padding-bottom: 0 !important;
    }
    [data-testid="stCaptionContainer"] {
        color: #667085 !important;
    }
    /* =====================================================
       BREADCRUMB
       ===================================================== */
    .page-breadcrumb {
        font-size: 13px;
        line-height: 18px;

        margin-top: -2px;
        margin-bottom: 20px;

        color: #667085;
    }
    .page-breadcrumb .home {
        color: #8FB8E8;
        font-weight: 500;
    }
    .page-breadcrumb .separator {
        color: #98A2B3;
        margin: 0 5px;
    }
    .page-breadcrumb .current {
        color: #667085;
    }
    /* =====================================================
       SIDEBAR
       ===================================================== */

    section[data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #08264d 0%,
            #061d3b 100%
        ) !important;

        min-width: 225px !important;
        max-width: 225px !important;
    }
    section[data-testid="stSidebar"] > div {
        padding-top: 0.6rem !important;
    }


    /* =====================================================
       LOGO
       ===================================================== */

    .sidebar-logo {
        display: flex;
        align-items: center;
        padding: 12px 0 22px 0;
        color: #ffffff !important;
    }
    .logo-icon {
        font-size: 20px;
        margin-right: 10px;
        line-height: 1;
    }
    .logo-title {
        font-size: 18px;
        font-weight: 700;
        line-height: 20px;

        color: #ffffff !important;
    }
    .logo-subtitle {
        font-size: 11px;

        color: #9bb8db !important;

        margin-top: 3px;
    }


    /* =====================================================
       GROUP TITLE
       ===================================================== */

    .menu-title {
        font-size: 10px;
        font-weight: 600;
        color: #91a9c8 !important;
        margin-top: 18px;
        margin-bottom: 7px;
        padding-left: 13px;
        letter-spacing: 0.6px;
        text-transform: uppercase;
    }

    /* =====================================================
       PAGE LINK
       ===================================================== */

    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"] {
        display: flex !important;
        align-items: center !important;
        width: calc(100% - 10px) !important;
        min-height: 42px !important;
        margin: 3px 5px !important;
        padding: 8px 12px !important;
        border-radius: 8px !important;
        background: transparent !important;
        text-decoration: none !important;
        color: #dce8f7 !important;
        transition:
            background 0.2s ease,
            color 0.2s ease !important;
    }


    /* =====================================================
       PAGE LINK - TEXT
       ===================================================== */

    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"]
    span {
        color: #dce8f7 !important;
        font-size: 13px !important;
        font-weight: 400 !important;
    }

    /* =====================================================
       PAGE LINK - ICON
       ===================================================== */

    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"]
    svg {
        color: #9db9db !important;
        fill: currentColor !important;
        width: 18px !important;
        height: 18px !important;
        margin-right: 10px !important;
    }


    /* =====================================================
       HOVER
       ===================================================== */

    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"]:hover {
        background: rgba(255, 255, 255, 0.09) !important;
        color: #ffffff !important;
    }

    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"]:hover span {
        color: #ffffff !important;
    }

    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"]:hover svg {
        color: #ffffff !important;
    }

    /* =====================================================
       ACTIVE PAGE
       ===================================================== */

    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"][aria-current="page"] {
        background: rgba(255, 255, 255, 0.12) !important;
        color: #ffffff !important;
        box-shadow:
            0 3px 10px rgba(0, 0, 0, 0.15);
    }


    /* ACTIVE PAGE - TEXT */
    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"][aria-current="page"]
    span {
        color: #ffffff !important;
        font-weight: 500 !important;
    }


    /* ACTIVE PAGE - ICON */
    section[data-testid="stSidebar"]
    a[data-testid="stPageLink-NavLink"][aria-current="page"]
    svg {
        color: #ffffff !important;
    }


    /* =====================================================
       SIDEBAR USER
       ===================================================== */

    .sidebar-user {
        position: fixed;
        bottom: 12px;
        left: 10px;
        width: 205px;
        display: flex;
        align-items: center;
        padding: 10px;
        background: rgba(255, 255, 255, 0.07);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 9px;
        color: white;
    }


    /* =====================================================
       USER AVATAR
       ===================================================== */
    .user-avatar {
        width: 32px;
        height: 32px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        background: #ffffff;
        color: #174b8a;
        font-weight: 700;
        margin-right: 9px;
    }

    /* =====================================================
       USER INFO
       ===================================================== */

    .user-info {
        flex: 1;
    }

    .user-name {
        font-size: 13px;
        font-weight: 600;
        color: #ffffff;
    }

    .user-role {
        font-size: 10px;
        color: #9db3cf;
        margin-top: 2px;
    }

    .user-arrow {
        color: #b9c8da;
        font-size: 16px;
    }

    /* =====================================================
       MAIN CONTENT
       ===================================================== */
    .block-container {
        padding-top: 1.5rem !important;
    }
    
    </style>
    """,
    unsafe_allow_html=True
)
# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="HRM AI Dashboard",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# PAGE DEFINITIONS
# =========================================================

dashboard = st.Page(
    "pages/dashboard.py",
    title="Trang chủ",
    icon=":material/home:",
    default=True
)

employee = st.Page(
    "pages/employee.py",
    title="Nhân viên",
    icon=":material/person:"
)

department = st.Page(
    "pages/department.py",
    title="Phòng ban",
    icon=":material/business:"
)
DataAnalyst = st.Page(
    "pages/DataAnalystPage.py",
    icon=":material/business:"
)

# upload_join = st.Page(
#     "pages/upload_join.py",
#     title="Upload & Join dữ liệu",
#     icon=":material/upload_file:"
# )

# chart_analysis = st.Page(
#     "pages/chart_analysis.py",
#     title="Biểu đồ & Phân tích",
#     icon=":material/bar_chart:"
# )

# ai_report = st.Page(
#     "pages/ai_report.py",
#     title="Báo cáo AI",
#     icon=":material/auto_awesome:"
# )



# =========================================================
# NAVIGATION
# =========================================================

pg = st.navigation(
    {
        "Trang chủ": [
            dashboard
        ],

        "Quản lý": [
            employee,
            department
        ],

        "AI PHÂN TÍCH": [
            DataAnalyst
        ],
    },
    position="hidden"
)


# =========================================================
# CUSTOM SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown(
        """
        <style>
        .submenu-item {
            display: flex;
            align-items: center;
            gap: 10px;

            width: 100%;
            box-sizing: border-box;

            padding: 9px 12px;
            margin: 3px 0;

            border-radius: 7px;

            color: #667085;
            background: transparent;

            text-decoration: none;

            font-size: 14px;
            font-weight: 500;

            transition:
                background-color 0.2s ease,
                color 0.2s ease;
        }

        .submenu-item:hover {
            background-color: #EAF2FF;
            color: #174B8A;
            text-decoration: none;
        }

        .submenu-icon {
            width: 20px;
            min-width: 20px;

            display: flex;
            justify-content: center;
            align-items: center;

            font-size: 16px;
        }
        /* 1. Reset chiều cao và khoảng cách của Header Sidebar */
        [data-testid="stSidebarHeader"] {
            height: 0px !important;
            min-height: unset !important;
            margin-bottom: 0px !important;
            padding-top: 0.5rem !important;
            padding-bottom: 0px !important;
        }

        /* 2. Giảm khoảng trống đệm phía trên của phần chứa nội dung (User Content) */
        [data-testid="stSidebarUserContent"] {
            padding-top: 0px !important;
        }

        /* 3. Đưa spacer về 0 nếu không sử dụng logo mặc định của Streamlit */
        [data-testid="stLogoSpacer"] {
            display: none !important;
        }
        </style>
    """,
        unsafe_allow_html=True,
    )
    # -----------------------------------------------------
    # LOGO
    # -----------------------------------------------------
    
    st.markdown(
        """
        <div class="sidebar-logo">
            <div class="logo-icon">👥</div>
            <div class="logo-text">
                <div class="logo-title">HRM AI Dashboard</div>
                <div class="logo-subtitle">Dashboard</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.page_link(
        dashboard,
        label="Trang chủ",
        icon=":material/home:"
        )
    
    # AI PHÂN TÍCH
    st.markdown(
        "<div class='menu-title'>AI PHÂN TÍCH</div>",
        unsafe_allow_html=True
    )

    st.page_link(
        DataAnalyst,
        label="Upload & Join data",
        icon=":material/file_open:"
    )
    st.page_link(
        department,
        label="Biển đồ & phân tích",
        icon=":material/insights:"
    )

    # QUẢN LÝ
    st.markdown(
        "<div class='menu-title'>QUẢN LÝ</div>",
        unsafe_allow_html=True
    )

    st.page_link(
        employee,
        label="Nhân viên",
        icon=":material/person:"
    )

    st.page_link(
        department,
        label="Phòng ban",
        icon=":material/business:"
    )


    
pg.run()