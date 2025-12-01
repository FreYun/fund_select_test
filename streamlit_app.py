"""
每日市场跟踪 - Streamlit版本
"""
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
import requests
import os

# 页面配置
st.set_page_config(
    page_title="每日市场跟踪",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 自定义CSS样式
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .metric-card {
        background: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
    }
    .data-table {
        background: white;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .positive {
        color: #12b412;
        font-weight: bold;
    }
    .negative {
        color: red;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def get_date_info():
    """获取日期信息"""
    today = datetime.now()
    yesterday = today - timedelta(days=1)
    weekdays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
    
    return {
        'today': today.strftime('%Y-%m-%d'),
        'yesterday': yesterday.strftime('%Y-%m-%d'),
        'today_display': today.strftime('%Y年%m月%d日'),
        'today_weekday': weekdays[today.weekday()],
        'yesterday_weekday': weekdays[yesterday.weekday()]
    }

@st.cache_data(ttl=300)  # 缓存5分钟
def get_fund_tracking_data():
    """获取资金跟踪数据（优先从API获取，失败则使用模拟数据）"""
    # 尝试从API获取数据
    # 优先使用Secrets配置，其次使用环境变量，最后使用默认值
    api_url = None
    try:
        api_url = st.secrets.get("API_URL")
    except:
        pass
    
    if not api_url:
        import os
        api_url = os.environ.get("API_URL", "http://localhost:5001/api/market/fund-tracking")
    
    try:
        response = requests.get(api_url, timeout=5)
        if response.status_code == 200:
            api_data = response.json()
            # 转换API数据格式
            date_info = {
                'today': api_data.get('today', get_date_info()['today']),
                'yesterday': api_data.get('yesterday', get_date_info()['yesterday']),
                'today_display': api_data.get('today_display', get_date_info()['today_display']),
                'today_weekday': api_data.get('today_weekday', get_date_info()['today_weekday']),
                'yesterday_weekday': api_data.get('yesterday_weekday', get_date_info()['yesterday_weekday'])
            }
            
            return {
                'date_info': date_info,
                'open_market': {
                    'reverse_mature_7d': api_data.get('reverse_mature_7d', 0),
                    'reverse_mature_14d': api_data.get('reverse_mature_14d', 0),
                    'treasury_mature': api_data.get('treasury_mature', 0),
                    'mlf_mature': api_data.get('mlf_mature', 0),
                    'sum_mature': api_data.get('sum_mature', 0),
                    'reverse_operate_7d': api_data.get('reverse_operate_7d', 0),
                    'reverse_operate_14d': api_data.get('reverse_operate_14d', 0),
                    'treasury_operate': api_data.get('treasury_operate', 0),
                    'mlf_operate': api_data.get('mlf_operate', 0),
                    'sum_operate': api_data.get('sum_operate', 0),
                    'net_amount': api_data.get('net_amount', 0)
                },
                'spread': [
                    {'name': 'DR001-2.0%', 'current': api_data.get('dr001_m_2', 0), 
                     'previous': api_data.get('dr001_m_2', 0) - api_data.get('dr001_m_2_change', 0), 
                     'change': api_data.get('dr001_m_2_change', 0)},
                    {'name': 'DR007-2.20%', 'current': api_data.get('dr007_m_2', 0), 
                     'previous': api_data.get('dr007_m_2', 0) - api_data.get('dr007_m_2_change', 0), 
                     'change': api_data.get('dr007_m_2_change', 0)},
                    {'name': 'DR007-DR001', 'current': api_data.get('dr007_m_dr001', 0), 
                     'previous': api_data.get('dr007_m_dr001', 0) - api_data.get('dr007_m_dr001_change', 0), 
                     'change': api_data.get('dr007_m_dr001_change', 0)},
                    {'name': 'R007-DR007', 'current': api_data.get('r007_m_dr007', 0), 
                     'previous': api_data.get('r007_m_dr007', 0) - api_data.get('r007_m_dr007_change', 0), 
                     'change': api_data.get('r007_m_dr007_change', 0)}
                ],
                'rate_matrix': {
                    'R': [
                        {'name': 'R001', 'current': api_data.get('r001', 0), 'previous': api_data.get('last_r001', 0), 
                         'change': api_data.get('r001_chg', 0), 'volume': api_data.get('r001_vol', 0), 
                         'vol_pct': api_data.get('r001_vol_pct', 0)},
                        {'name': 'R007', 'current': api_data.get('r007', 0), 'previous': api_data.get('last_r007', 0), 
                         'change': api_data.get('r007_chg', 0), 'volume': api_data.get('r007_vol', 0), 
                         'vol_pct': api_data.get('r007_vol_pct', 0)},
                        {'name': 'R014', 'current': api_data.get('r014', 0), 'previous': api_data.get('last_r014', 0), 
                         'change': api_data.get('r014_chg', 0), 'volume': api_data.get('r014_vol', 0), 
                         'vol_pct': api_data.get('r014_vol_pct', 0)}
                    ],
                    'DR': [
                        {'name': 'DR001', 'current': api_data.get('dr001', 0), 'previous': api_data.get('last_dr001', 0), 
                         'change': api_data.get('dr001_chg', 0)},
                        {'name': 'DR007', 'current': api_data.get('dr007', 0), 'previous': api_data.get('last_dr007', 0), 
                         'change': api_data.get('dr007_chg', 0)},
                        {'name': 'DR014', 'current': api_data.get('dr014', 0), 'previous': api_data.get('last_dr014', 0), 
                         'change': api_data.get('dr014_chg', 0)}
                    ],
                    'GC': [
                        {'name': 'GC001', 'current': api_data.get('gc001', 0), 'previous': api_data.get('last_gc001', 0), 
                         'change': api_data.get('gc001_chg', 0)},
                        {'name': 'GC007', 'current': api_data.get('gc007', 0), 'previous': api_data.get('last_gc007', 0), 
                         'change': api_data.get('gc007_chg', 0)},
                        {'name': 'GC014', 'current': api_data.get('gc014', 0), 'previous': api_data.get('last_gc014', 0), 
                         'change': api_data.get('gc014_chg', 0)}
                    ]
                },
                'shibor': {
                    'on': {'current': api_data.get('shibor_on', 0), 'previous': api_data.get('last_shibor_on', 0), 
                           'change': api_data.get('shibor_on_chg', 0)},
                    '1w': {'current': api_data.get('shibor_1w', 0), 'previous': api_data.get('last_shibor_1w', 0), 
                           'change': api_data.get('shibor_1w_chg', 0)},
                    '1m': {'current': api_data.get('shibor_1m', 0), 'previous': api_data.get('last_shibor_1m', 0), 
                           'change': api_data.get('shibor_1m_chg', 0)},
                    '3m': {'current': api_data.get('shibor_3m', 0), 'previous': api_data.get('last_shibor_3m', 0), 
                           'change': api_data.get('shibor_3m_chg', 0)},
                    '6m': {'current': api_data.get('shibor_6m', 0), 'previous': api_data.get('last_shibor_6m', 0), 
                           'change': api_data.get('shibor_6m_chg', 0)},
                    '1y': {'current': api_data.get('shibor_1y', 0), 'previous': api_data.get('last_shibor_1y', 0), 
                           'change': api_data.get('shibor_1y_chg', 0)}
                },
                'ncd': {
                    '1m': {'current': api_data.get('ncd_1m', 0), 'previous': api_data.get('last_ncd_1m', 0), 
                           'change': api_data.get('ncd_1m_chg', 0)},
                    '3m': {'current': api_data.get('ncd_3m', 0), 'previous': api_data.get('last_ncd_3m', 0), 
                           'change': api_data.get('ncd_3m_chg', 0)},
                    '6m': {'current': api_data.get('ncd_6m', 0), 'previous': api_data.get('last_ncd_6m', 0), 
                           'change': api_data.get('ncd_6m_chg', 0)},
                    '1y': {'current': api_data.get('ncd_1y', 0), 'previous': api_data.get('last_ncd_1y', 0), 
                           'change': api_data.get('ncd_1y_chg', 0)}
                }
            }
    except Exception as e:
        st.warning(f"⚠️ 无法从API获取数据，使用模拟数据。错误: {str(e)}")
    
    # 如果API失败，使用模拟数据
    date_info = get_date_info()
    
    return {
        'date_info': date_info,
        'open_market': {
            'reverse_mature_7d': 3750,
            'reverse_mature_14d': 0,
            'treasury_mature': 0,
            'mlf_mature': 0,
            'sum_mature': 3750,
            'reverse_operate_7d': 3013,
            'reverse_operate_14d': 0,
            'treasury_operate': 0,
            'mlf_operate': 0,
            'sum_operate': 3013,
            'net_amount': -737
        },
        'spread': [
            {'name': 'DR001-2.0%', 'current': -69.67, 'previous': -68.86, 'change': -0.81},
            {'name': 'DR007-2.20%', 'current': -73.32, 'previous': -75.36, 'change': 2.04},
            {'name': 'DR007-DR001', 'current': 16.35, 'previous': 13.50, 'change': 2.85},
            {'name': 'R007-DR007', 'current': 5.54, 'previous': 7.21, 'change': -1.67}
        ],
        'rate_matrix': {
            'R': [
                {'name': 'R001', 'current': 1.4252, 'previous': 1.3706, 'change': 5.46, 'volume': 52395, 'vol_pct': 91.10},
                {'name': 'R007', 'current': 1.5222, 'previous': 1.5185, 'change': 0.37, 'volume': 4770, 'vol_pct': 8.29},
                {'name': 'R014', 'current': 1.5191, 'previous': 1.5309, 'change': -1.18, 'volume': 347, 'vol_pct': 0.60}
            ],
            'DR': [
                {'name': 'DR001', 'current': 1.3033, 'previous': 1.3114, 'change': -0.81},
                {'name': 'DR007', 'current': 1.4668, 'previous': 1.4464, 'change': 2.04},
                {'name': 'DR014', 'current': 1.4865, 'previous': 1.4943, 'change': -0.78}
            ],
            'GC': [
                {'name': 'GC001', 'current': 1.5190, 'previous': 1.3930, 'change': 12.60},
                {'name': 'GC007', 'current': 1.5140, 'previous': 1.5080, 'change': 0.60},
                {'name': 'GC014', 'current': 1.5030, 'previous': 1.5000, 'change': 0.30}
            ]
        },
        'shibor': {
            'on': {'current': 1.3033, 'previous': 1.3114, 'change': -0.81},
            '1w': {'current': 1.4668, 'previous': 1.4464, 'change': 2.04},
            '1m': {'current': 1.4865, 'previous': 1.4943, 'change': -0.78},
            '3m': {'current': 1.5030, 'previous': 1.5000, 'change': 0.30},
            '6m': {'current': 1.5100, 'previous': 1.5050, 'change': 0.50},
            '1y': {'current': 1.5200, 'previous': 1.5120, 'change': 0.80}
        },
        'ncd': {
            '1m': {'current': 1.4865, 'previous': 1.4943, 'change': -0.78},
            '3m': {'current': 1.5030, 'previous': 1.5000, 'change': 0.30},
            '6m': {'current': 1.5100, 'previous': 1.5050, 'change': 0.50},
            '1y': {'current': 1.5200, 'previous': 1.5120, 'change': 0.80}
        }
    }

def format_change(change):
    """格式化变动值"""
    if change > 0:
        return f'<span class="positive">▲ {abs(change)}</span>'
    elif change < 0:
        return f'<span class="negative">▼ {abs(change)}</span>'
    return '0'

def create_rate_trend_chart(rate_type, dates, values):
    """创建利率走势图表"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates,
        y=values,
        mode='lines',
        name=rate_type,
        line=dict(color='#667eea', width=2),
        fill='tozeroy',
        fillcolor='rgba(102, 126, 234, 0.1)'
    ))
    fig.update_layout(
        title=f'{rate_type} 利率走势',
        xaxis_title='日期',
        yaxis_title='利率 (%)',
        height=300,
        margin=dict(l=0, r=0, t=40, b=0),
        template='plotly_white'
    )
    return fig

# 主应用
def main():
    # 标题
    st.markdown('<div class="main-header"><h1>📊 每日市场跟踪</h1></div>', unsafe_allow_html=True)
    
    # 获取数据
    data = get_fund_tracking_data()
    date_info = data['date_info']
    
    # Tab切换
    tab1, tab2, tab3 = st.tabs(["资金跟踪", "债市分析", "大类资产"])
    
    with tab1:
        # 日期显示
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"**日期：** {date_info['today']}({date_info['today_weekday']}) VS {date_info['yesterday']}({date_info['yesterday_weekday']})")
        with col2:
            if st.button("🔄 刷新数据"):
                st.rerun()
        
        # 数据口径说明
        with st.expander("📋 数据口径", expanded=False):
            st.markdown(f"""
            - **日期：** {date_info['today']}({date_info['today_weekday']}) VS {date_info['yesterday']}({date_info['yesterday_weekday']})
            - **单位：** %，bp，亿元
            - **趋势图：** 为近60个交易日趋势图
            """)
        
        # 公开市场净投放
        st.subheader("公开市场净投放")
        open_market = data['open_market']
        
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        with col1:
            st.metric("净回笼", f"{open_market['net_amount']}", delta=None)
        
        # 表格
        df_open_market = pd.DataFrame({
            '类型': ['到期', '投放'],
            '逆回购7D': [open_market['reverse_mature_7d'], open_market['reverse_operate_7d']],
            '逆回购14D-28D': [open_market['reverse_mature_14d'], open_market['reverse_operate_14d']],
            '国库1M-3M': [open_market['treasury_mature'], open_market['treasury_operate']],
            'MLF 1Y': [open_market['mlf_mature'], open_market['mlf_operate']],
            '合计': [open_market['sum_mature'], open_market['sum_operate']]
        })
        st.dataframe(df_open_market, use_container_width=True, hide_index=True)
        
        # 主要品种利差
        st.subheader("主要品种利差")
        spread_data = data['spread']
        df_spread = pd.DataFrame(spread_data)
        df_spread['变动'] = df_spread['change'].apply(lambda x: format_change(x))
        df_spread_display = df_spread[['name', 'current', 'previous', '变动']].copy()
        df_spread_display.columns = ['品种', '当日', '上日', '变动']
        st.dataframe(df_spread_display, use_container_width=True, hide_index=True)
        
        # 利率矩阵
        st.subheader("利率矩阵")
        matrix_tab = st.radio("选择类型", ["回购利率", "货币票据"], horizontal=True)
        
        if matrix_tab == "回购利率":
            # R系列
            st.markdown("**R系列**")
            r_data = data['rate_matrix']['R']
            df_r = pd.DataFrame(r_data)
            df_r['变动'] = df_r['change'].apply(lambda x: format_change(x))
            df_r_display = df_r[['name', 'current', 'previous', '变动', 'volume', 'vol_pct']].copy()
            df_r_display.columns = ['品种', '当前值', '上日', '变动', '成交量', '占比%']
            st.dataframe(df_r_display, use_container_width=True, hide_index=True)
            
            # DR系列
            st.markdown("**DR系列**")
            dr_data = data['rate_matrix']['DR']
            df_dr = pd.DataFrame(dr_data)
            df_dr['变动'] = df_dr['change'].apply(lambda x: format_change(x))
            df_dr_display = df_dr[['name', 'current', 'previous', '变动']].copy()
            df_dr_display.columns = ['品种', '当前值', '上日', '变动']
            st.dataframe(df_dr_display, use_container_width=True, hide_index=True)
            
            # GC系列
            st.markdown("**GC系列**")
            gc_data = data['rate_matrix']['GC']
            df_gc = pd.DataFrame(gc_data)
            df_gc['变动'] = df_gc['change'].apply(lambda x: format_change(x))
            df_gc_display = df_gc[['name', 'current', 'previous', '变动']].copy()
            df_gc_display.columns = ['品种', '当前值', '上日', '变动']
            st.dataframe(df_gc_display, use_container_width=True, hide_index=True)
        
        # 利率走势
        st.subheader("利率走势")
        rate_type = st.selectbox("选择利率类型", ["R001", "DR001", "GC001", "NCD(AAA)", "SHIBOR"])
        
        # 生成示例数据（实际应从API获取）
        import random
        dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(60, 0, -1)]
        base_value = 1.5
        values = [base_value + random.uniform(-0.1, 0.1) for _ in range(60)]
        
        fig = create_rate_trend_chart(rate_type, dates, values)
        st.plotly_chart(fig, use_container_width=True)
        
        # 显示当前数据
        if rate_type == "SHIBOR":
            st.markdown("**SHIBOR数据**")
            shibor_data = data['shibor']
            df_shibor = pd.DataFrame([
                {'期限': 'O/N', '当前值': shibor_data['on']['current'], '上日': shibor_data['on']['previous'], '变动': shibor_data['on']['change']},
                {'期限': '1W', '当前值': shibor_data['1w']['current'], '上日': shibor_data['1w']['previous'], '变动': shibor_data['1w']['change']},
                {'期限': '1M', '当前值': shibor_data['1m']['current'], '上日': shibor_data['1m']['previous'], '变动': shibor_data['1m']['change']},
                {'期限': '3M', '当前值': shibor_data['3m']['current'], '上日': shibor_data['3m']['previous'], '变动': shibor_data['3m']['change']},
                {'期限': '6M', '当前值': shibor_data['6m']['current'], '上日': shibor_data['6m']['previous'], '变动': shibor_data['6m']['change']},
                {'期限': '1Y', '当前值': shibor_data['1y']['current'], '上日': shibor_data['1y']['previous'], '变动': shibor_data['1y']['change']}
            ])
            df_shibor['变动'] = df_shibor['变动'].apply(lambda x: format_change(x))
            st.dataframe(df_shibor, use_container_width=True, hide_index=True)
        
        elif rate_type == "NCD(AAA)":
            st.markdown("**NCD数据**")
            ncd_data = data['ncd']
            df_ncd = pd.DataFrame([
                {'期限': '1M', '当前值': ncd_data['1m']['current'], '上日': ncd_data['1m']['previous'], '变动': ncd_data['1m']['change']},
                {'期限': '3M', '当前值': ncd_data['3m']['current'], '上日': ncd_data['3m']['previous'], '变动': ncd_data['3m']['change']},
                {'期限': '6M', '当前值': ncd_data['6m']['current'], '上日': ncd_data['6m']['previous'], '变动': ncd_data['6m']['change']},
                {'期限': '1Y', '当前值': ncd_data['1y']['current'], '上日': ncd_data['1y']['previous'], '变动': ncd_data['1y']['change']}
            ])
            df_ncd['变动'] = df_ncd['变动'].apply(lambda x: format_change(x))
            st.dataframe(df_ncd, use_container_width=True, hide_index=True)
    
    with tab2:
        st.info("债市分析内容 - 待填充数据")
    
    with tab3:
        st.info("大类资产内容 - 待填充数据")

if __name__ == '__main__':
    main()

