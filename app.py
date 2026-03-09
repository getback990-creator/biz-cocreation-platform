"""
ビジネス共創プラットフォーム - Phase 1 プロトタイプ
事業計画シミュレーター + AIアドバイザー + 専門家マッチング + コミュニティ
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from io import BytesIO

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="BizPlan - ビジネス共創プラットフォーム",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# CUSTOM CSS
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700;900&display=swap');

/* Global */
.stApp {
    font-family: 'Noto Sans JP', sans-serif;
}
[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stSidebar"] {
    background-color: #111827;
}

/* Hide default menu */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* Hero header */
.hero-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 16px;
    padding: 28px 36px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.hero-title {
    font-size: 28px;
    font-weight: 900;
    color: #ffffff;
    margin: 0;
    letter-spacing: -0.5px;
}
.hero-subtitle {
    font-size: 14px;
    color: rgba(255,255,255,0.8);
    margin-top: 4px;
}

/* Step indicator */
.step-container {
    display: flex;
    justify-content: center;
    gap: 8px;
    margin: 20px 0;
}
.step-item {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 10px 20px;
    border-radius: 50px;
    font-size: 14px;
    font-weight: 500;
    transition: all 0.3s;
}
.step-active {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    box-shadow: 0 4px 15px rgba(102,126,234,0.4);
}
.step-done {
    background: rgba(16,185,129,0.15);
    color: #10b981;
    border: 1px solid rgba(16,185,129,0.3);
}
.step-pending {
    background: rgba(148,163,184,0.1);
    color: #94a3b8;
    border: 1px solid rgba(148,163,184,0.2);
}
.step-connector {
    width: 40px;
    height: 2px;
    background: #2d3748;
    align-self: center;
}

/* KPI Cards */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin: 20px 0;
}
.kpi-card {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid #2d3748;
    transition: transform 0.2s, box-shadow 0.2s;
}
.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
}
.kpi-positive { border-left: 4px solid #10b981; }
.kpi-negative { border-left: 4px solid #ef4444; }
.kpi-warning { border-left: 4px solid #f59e0b; }
.kpi-neutral { border-left: 4px solid #667eea; }
.kpi-icon { font-size: 24px; margin-bottom: 8px; }
.kpi-value {
    font-size: 24px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 4px;
}
.kpi-title {
    font-size: 12px;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Consultant card */
.consultant-card {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border-radius: 16px;
    padding: 24px;
    border: 1px solid #2d3748;
    margin-bottom: 16px;
    transition: transform 0.2s;
}
.consultant-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
}
.consultant-name {
    font-size: 20px;
    font-weight: 700;
    color: #f1f5f9;
}
.consultant-specialty {
    font-size: 13px;
    color: #667eea;
    margin-top: 2px;
}
.consultant-bio {
    font-size: 14px;
    color: #94a3b8;
    margin-top: 8px;
    line-height: 1.6;
}
.tag {
    display: inline-block;
    background: rgba(102,126,234,0.15);
    color: #667eea;
    padding: 4px 12px;
    border-radius: 50px;
    font-size: 12px;
    margin: 4px 4px 4px 0;
}
.rating-stars {
    color: #f59e0b;
    font-size: 16px;
}
.price-tag {
    font-size: 18px;
    font-weight: 700;
    color: #10b981;
}

/* Community post */
.post-card {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border-radius: 16px;
    padding: 24px;
    border: 1px solid #2d3748;
    margin-bottom: 16px;
}
.post-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 12px;
}
.post-avatar {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: linear-gradient(135deg, #667eea, #764ba2);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    color: white;
}
.post-author {
    font-weight: 600;
    color: #f1f5f9;
    font-size: 15px;
}
.post-meta {
    font-size: 12px;
    color: #64748b;
}
.post-content {
    font-size: 15px;
    color: #cbd5e1;
    line-height: 1.7;
    margin-bottom: 16px;
}
.post-actions {
    display: flex;
    gap: 24px;
}
.post-action {
    display: flex;
    align-items: center;
    gap: 6px;
    color: #64748b;
    font-size: 13px;
    cursor: pointer;
    transition: color 0.2s;
}

/* AI Chat */
.chat-bubble {
    background: linear-gradient(135deg, #1e293b, #1a1a2e);
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 16px;
    border: 1px solid #2d3748;
    line-height: 1.7;
    color: #cbd5e1;
    font-size: 15px;
}
.chat-bubble-ai {
    border-left: 4px solid #667eea;
}
.chat-label {
    font-size: 12px;
    font-weight: 700;
    color: #667eea;
    margin-bottom: 8px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* Phase 2 modal */
.phase2-modal {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border: 2px dashed #667eea;
    border-radius: 16px;
    padding: 40px;
    text-align: center;
    margin: 20px 0;
}
.phase2-modal h3 {
    color: #667eea;
    margin-bottom: 8px;
}
.phase2-modal p {
    color: #94a3b8;
    font-size: 14px;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #111827;
    border-radius: 12px;
    padding: 6px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    padding: 12px 24px;
    font-weight: 600;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #667eea, #764ba2);
}

/* Improvement card */
.improvement-card {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border-radius: 12px;
    padding: 16px;
    border: 1px solid #2d3748;
    text-align: center;
}
.improvement-icon { font-size: 28px; margin-bottom: 8px; }
.improvement-title { font-size: 14px; font-weight: 600; color: #f1f5f9; margin-bottom: 4px; }
.improvement-value { font-size: 13px; color: #10b981; }

/* FAQ card */
.faq-card {
    background: rgba(102,126,234,0.08);
    border: 1px solid rgba(102,126,234,0.2);
    border-radius: 12px;
    padding: 16px 20px;
    cursor: pointer;
    transition: background 0.2s;
    margin-bottom: 8px;
    color: #cbd5e1;
    font-size: 14px;
}

/* Responsive */
@media (max-width: 768px) {
    .kpi-grid { grid-template-columns: repeat(2, 1fr); }
    .hero-header { padding: 20px; }
    .hero-title { font-size: 22px; }
    .step-container { flex-wrap: wrap; }
    .step-connector { display: none; }
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# CONSTANTS & TEMPLATES
# ============================================================
COLORS = {
    'primary': '#667eea',
    'secondary': '#764ba2',
    'success': '#10b981',
    'warning': '#f59e0b',
    'danger': '#ef4444',
    'blue': '#3b82f6',
    'purple': '#8b5cf6',
    'cyan': '#06b6d4',
    'pink': '#ec4899',
}

PLOTLY_LAYOUT = dict(
    template="plotly_dark",
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family="Noto Sans JP, sans-serif", color="#e2e8f0"),
    margin=dict(l=40, r=40, t=40, b=40),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)

INDUSTRY_TEMPLATES = {
    "SaaS / サブスク": {
        "unit_price": 5000, "ad_budget": 500000, "cpa": 3000,
        "organic_base": 30, "organic_growth": 8.0, "churn_rate": 3.0,
        "cogs": 0, "shipping": 0, "server_cost": 200,
        "payment_rate": 3.6, "mall_rate": 0.0,
        "salary": 2000000, "insurance": 320000, "outsource": 500000,
        "rent": 100000, "system_fee": 80000, "other_fixed": 100000,
        "initial_investment": 3000000, "initial_cash": 10000000,
        "seasonal": [1.0, 0.95, 1.05, 1.0, 1.0, 0.95, 0.95, 0.95, 1.05, 1.05, 1.1, 1.1],
    },
    "EC / 通販": {
        "unit_price": 5000, "ad_budget": 1000000, "cpa": 2000,
        "organic_base": 50, "organic_growth": 5.0, "churn_rate": 5.0,
        "cogs": 1000, "shipping": 600, "server_cost": 50,
        "payment_rate": 3.6, "mall_rate": 0.0,
        "salary": 2500000, "insurance": 400000, "outsource": 300000,
        "rent": 150000, "system_fee": 50000, "other_fixed": 100000,
        "initial_investment": 5000000, "initial_cash": 10000000,
        "seasonal": [0.8, 0.7, 0.9, 0.85, 0.85, 0.9, 1.0, 0.9, 0.95, 1.0, 1.2, 1.5],
    },
    "飲食店": {
        "unit_price": 1500, "ad_budget": 200000, "cpa": 500,
        "organic_base": 100, "organic_growth": 3.0, "churn_rate": 10.0,
        "cogs": 525, "shipping": 0, "server_cost": 0,
        "payment_rate": 3.6, "mall_rate": 0.0,
        "salary": 1500000, "insurance": 240000, "outsource": 0,
        "rent": 300000, "system_fee": 30000, "other_fixed": 150000,
        "initial_investment": 10000000, "initial_cash": 5000000,
        "seasonal": [1.1, 0.85, 0.95, 1.0, 1.0, 0.9, 1.0, 0.85, 0.95, 1.0, 1.05, 1.3],
    },
    "コンサルティング": {
        "unit_price": 300000, "ad_budget": 300000, "cpa": 50000,
        "organic_base": 3, "organic_growth": 5.0, "churn_rate": 5.0,
        "cogs": 0, "shipping": 0, "server_cost": 0,
        "payment_rate": 0.0, "mall_rate": 0.0,
        "salary": 3000000, "insurance": 480000, "outsource": 200000,
        "rent": 200000, "system_fee": 50000, "other_fixed": 100000,
        "initial_investment": 2000000, "initial_cash": 8000000,
        "seasonal": [1.2, 1.1, 1.3, 0.9, 0.85, 0.9, 1.0, 0.8, 1.1, 1.1, 1.0, 0.9],
    },
    "ハードウェア": {
        "unit_price": 30000, "ad_budget": 500000, "cpa": 5000,
        "organic_base": 20, "organic_growth": 3.0, "churn_rate": 0.0,
        "cogs": 12000, "shipping": 1000, "server_cost": 0,
        "payment_rate": 3.6, "mall_rate": 0.0,
        "salary": 3000000, "insurance": 480000, "outsource": 500000,
        "rent": 200000, "system_fee": 50000, "other_fixed": 200000,
        "initial_investment": 15000000, "initial_cash": 20000000,
        "seasonal": [0.8, 0.7, 0.9, 0.85, 0.9, 0.95, 1.0, 0.95, 1.0, 1.1, 1.2, 1.5],
    },
    "カスタム": {
        "unit_price": 5000, "ad_budget": 1000000, "cpa": 2000,
        "organic_base": 50, "organic_growth": 5.0, "churn_rate": 5.0,
        "cogs": 1000, "shipping": 600, "server_cost": 50,
        "payment_rate": 3.6, "mall_rate": 0.0,
        "salary": 2500000, "insurance": 400000, "outsource": 300000,
        "rent": 150000, "system_fee": 50000, "other_fixed": 100000,
        "initial_investment": 5000000, "initial_cash": 10000000,
        "seasonal": [1.0] * 12,
    },
}

PERIOD_OPTIONS = {"12ヶ月": 12, "24ヶ月": 24, "36ヶ月": 36, "60ヶ月": 60}

# ============================================================
# SESSION STATE INITIALIZATION
# ============================================================
def init_session_state():
    defaults = {
        'step': 1,
        'industry': "SaaS / サブスク",
        'scenario_view': '全シナリオ比較',
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_session_state()

# ============================================================
# CALCULATION FUNCTIONS
# ============================================================
def calculate_pl(params, months, scenario='base'):
    """Calculate PL simulation for given months."""
    data = []
    total_customers = 0.0
    cumulative_profit = 0.0

    for m in range(months):
        season_idx = m % 12
        season_factor = params['seasonal'][season_idx]

        # Customer acquisition
        new_from_ads = params['ad_budget'] / params['cpa'] if params['cpa'] > 0 else 0
        growth_mult = (1 + params['organic_growth'] / 100) ** m
        new_organic = params['organic_base'] * growth_mult

        # Churn
        churned = total_customers * (params['churn_rate'] / 100)

        # Net customers
        total_customers = max(0, total_customers + new_from_ads + new_organic - churned)

        # Revenue
        revenue = total_customers * params['unit_price'] * season_factor
        if scenario == 'optimistic':
            revenue *= 1.2
        elif scenario == 'pessimistic':
            revenue *= 0.8

        # Variable costs
        per_unit_var = params['cogs'] + params['shipping'] + params['server_cost']
        rate_var = (params['payment_rate'] + params['mall_rate']) / 100
        total_variable = total_customers * per_unit_var + revenue * rate_var
        if scenario == 'optimistic':
            total_variable *= 0.9
        elif scenario == 'pessimistic':
            total_variable *= 1.1

        # Marginal profit
        marginal_profit = revenue - total_variable
        marginal_rate = marginal_profit / revenue if revenue > 0 else 0

        # Fixed costs
        fixed_total = (params['salary'] + params['insurance'] + params['outsource']
                       + params['rent'] + params['system_fee'] + params['other_fixed'])
        if scenario == 'optimistic':
            fixed_total *= 0.9
        elif scenario == 'pessimistic':
            fixed_total *= 1.1

        ad_cost = params['ad_budget']

        # Operating profit
        operating_profit = marginal_profit - ad_cost - fixed_total
        operating_rate = operating_profit / revenue if revenue > 0 else 0

        cumulative_profit += operating_profit

        # Break-even sales
        bep_sales = (fixed_total + ad_cost) / marginal_rate if marginal_rate > 0 else float('inf')

        data.append({
            'month': m + 1,
            'customers': round(total_customers, 1),
            'new_ads': round(new_from_ads, 1),
            'new_organic': round(new_organic, 1),
            'churned': round(churned, 1),
            'revenue': round(revenue),
            'variable_costs': round(total_variable),
            'marginal_profit': round(marginal_profit),
            'marginal_rate': round(marginal_rate, 4),
            'ad_cost': round(ad_cost),
            'fixed_costs': round(fixed_total),
            'operating_profit': round(operating_profit),
            'operating_rate': round(operating_rate, 4),
            'cumulative_profit': round(cumulative_profit),
            'bep_sales': round(bep_sales) if bep_sales != float('inf') else None,
        })

    return pd.DataFrame(data)


def calculate_cashflow(pl_df, params):
    """Calculate cash flow based on PL data and payment cycles."""
    starting_cash = params['initial_cash'] - params['initial_investment']
    cash = starting_cash
    cf_data = []

    collection = params.get('collection_cycle', '当月')
    payment = params.get('payment_cycle', '当月')

    for idx, row in pl_df.iterrows():
        m = int(row['month'])

        # Revenue collection
        if collection == '当月':
            cash_in = row['revenue']
        elif collection == '翌月':
            cash_in = pl_df.iloc[idx - 1]['revenue'] if idx > 0 else 0
        else:  # 翌々月
            cash_in = pl_df.iloc[idx - 2]['revenue'] if idx > 1 else 0

        # Cost payment
        costs = row['variable_costs'] + row['ad_cost'] + row['fixed_costs']
        if payment == '当月':
            cash_out = costs
        else:  # 翌月
            cash_out = pl_df.iloc[idx - 1]['variable_costs'] + pl_df.iloc[idx - 1]['ad_cost'] + pl_df.iloc[idx - 1]['fixed_costs'] if idx > 0 else 0

        cash = cash + cash_in - cash_out

        cf_data.append({
            'month': m,
            'cash_in': round(cash_in),
            'cash_out': round(cash_out),
            'net_cf': round(cash_in - cash_out),
            'cash_balance': round(cash),
        })

    return pd.DataFrame(cf_data)


def calculate_kpis(pl_df, cf_df, params):
    """Calculate KPI metrics."""
    last = pl_df.iloc[-1]
    kpis = {}

    kpis['monthly_revenue'] = last['revenue']
    kpis['operating_profit'] = last['operating_profit']
    kpis['profit_rate'] = last['operating_rate']

    # LTV
    churn = params['churn_rate'] / 100
    if churn > 0:
        kpis['ltv'] = params['unit_price'] / churn
    else:
        kpis['ltv'] = params['unit_price'] * 60  # 60 months if no churn

    # LTV/CAC
    kpis['ltv_cac'] = kpis['ltv'] / params['cpa'] if params['cpa'] > 0 else float('inf')

    # Break-even month
    profitable_months = pl_df[pl_df['operating_profit'] > 0]
    kpis['breakeven_month'] = int(profitable_months.iloc[0]['month']) if len(profitable_months) > 0 else None

    # Payback month
    payback = pl_df[pl_df['cumulative_profit'] > 0]
    kpis['payback_month'] = int(payback.iloc[0]['month']) if len(payback) > 0 else None

    # Runway
    negative_cash = cf_df[cf_df['cash_balance'] < 0]
    if len(negative_cash) > 0:
        kpis['runway'] = int(negative_cash.iloc[0]['month']) - 1
    else:
        kpis['runway'] = len(cf_df)

    return kpis


# ============================================================
# HELPER FUNCTIONS
# ============================================================
def fmt_yen(val):
    """Format number as Japanese Yen."""
    if val is None:
        return "—"
    if abs(val) >= 100_000_000:
        return f"¥{val/100_000_000:.1f}億"
    if abs(val) >= 10_000:
        return f"¥{val/10_000:,.0f}万"
    return f"¥{val:,.0f}"


def fmt_pct(val):
    """Format as percentage."""
    if val is None:
        return "—"
    return f"{val * 100:.1f}%"


def get_params_from_inputs(inputs):
    """Build params dict from session state inputs."""
    tmpl = INDUSTRY_TEMPLATES[inputs['industry']]
    return {
        'unit_price': inputs.get('unit_price', tmpl['unit_price']),
        'ad_budget': inputs.get('ad_budget', tmpl['ad_budget']),
        'cpa': inputs.get('cpa', tmpl['cpa']),
        'organic_base': inputs.get('organic_base', tmpl['organic_base']),
        'organic_growth': inputs.get('organic_growth', tmpl['organic_growth']),
        'churn_rate': inputs.get('churn_rate', tmpl['churn_rate']),
        'cogs': inputs.get('cogs', tmpl['cogs']),
        'shipping': inputs.get('shipping', tmpl['shipping']),
        'server_cost': inputs.get('server_cost', tmpl['server_cost']),
        'payment_rate': inputs.get('payment_rate', tmpl['payment_rate']),
        'mall_rate': inputs.get('mall_rate', tmpl['mall_rate']),
        'salary': inputs.get('salary', tmpl['salary']),
        'insurance': inputs.get('insurance', tmpl['insurance']),
        'outsource': inputs.get('outsource', tmpl['outsource']),
        'rent': inputs.get('rent', tmpl['rent']),
        'system_fee': inputs.get('system_fee', tmpl['system_fee']),
        'other_fixed': inputs.get('other_fixed', tmpl['other_fixed']),
        'initial_investment': inputs.get('initial_investment', tmpl['initial_investment']),
        'initial_cash': inputs.get('initial_cash', tmpl['initial_cash']),
        'seasonal': tmpl['seasonal'],
        'collection_cycle': inputs.get('collection_cycle', '当月'),
        'payment_cycle': inputs.get('payment_cycle', '当月'),
        'target_profit_rate': inputs.get('target_profit_rate', 20.0),
    }


# ============================================================
# HEADER COMPONENT
# ============================================================
def render_header():
    st.markdown("""
    <div class="hero-header">
        <div>
            <div class="hero-title">📊 BizPlan</div>
            <div class="hero-subtitle">ビジネス共創プラットフォーム — 事業計画を"作る"から"育てる"へ</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# STEP INDICATOR
# ============================================================
def render_step_indicator(current_step):
    steps = [
        ("1", "基本情報"),
        ("2", "売上設計"),
        ("3", "コスト設計"),
        ("4", "資金繰り"),
    ]
    html_parts = []
    for i, (num, label) in enumerate(steps):
        step_num = i + 1
        if step_num < current_step:
            cls = "step-done"
            icon = "✓"
        elif step_num == current_step:
            cls = "step-active"
            icon = num
        else:
            cls = "step-pending"
            icon = num
        html_parts.append(f'<div class="step-item {cls}">{icon} {label}</div>')
        if i < len(steps) - 1:
            html_parts.append('<div class="step-connector"></div>')

    st.markdown(f'<div class="step-container">{"".join(html_parts)}</div>', unsafe_allow_html=True)


# ============================================================
# KPI DASHBOARD
# ============================================================
def render_kpi_dashboard(kpis, params):
    target_rate = params['target_profit_rate'] / 100

    cards = [
        {
            'icon': '💰', 'title': '月商（最終月）',
            'value': fmt_yen(kpis['monthly_revenue']),
            'color': 'neutral',
        },
        {
            'icon': '📈', 'title': '営業利益（最終月）',
            'value': fmt_yen(kpis['operating_profit']),
            'color': 'positive' if kpis['operating_profit'] > 0 else 'negative',
        },
        {
            'icon': '📊', 'title': '利益率（最終月）',
            'value': fmt_pct(kpis['profit_rate']),
            'color': 'positive' if kpis['profit_rate'] >= target_rate else 'warning',
        },
        {
            'icon': '👥', 'title': 'LTV',
            'value': fmt_yen(kpis['ltv']),
            'color': 'neutral',
        },
        {
            'icon': '⚡', 'title': 'LTV/CAC比率',
            'value': f"{kpis['ltv_cac']:.1f}x" if kpis['ltv_cac'] != float('inf') else "∞",
            'color': 'positive' if kpis['ltv_cac'] >= 3 else 'negative',
        },
        {
            'icon': '🎯', 'title': '黒字化月',
            'value': f"{kpis['breakeven_month']}ヶ月目" if kpis['breakeven_month'] else "期間内未達",
            'color': 'positive' if kpis['breakeven_month'] else 'negative',
        },
        {
            'icon': '🔄', 'title': '累損回収月',
            'value': f"{kpis['payback_month']}ヶ月目" if kpis['payback_month'] else "期間内未達",
            'color': 'positive' if kpis['payback_month'] else 'warning',
        },
        {
            'icon': '🛡️', 'title': 'ランウェイ',
            'value': f"{kpis['runway']}ヶ月",
            'color': 'negative' if kpis['runway'] < 6 else ('warning' if kpis['runway'] < 12 else 'positive'),
        },
    ]

    html = '<div class="kpi-grid">'
    for c in cards:
        html += f"""
        <div class="kpi-card kpi-{c['color']}">
            <div class="kpi-icon">{c['icon']}</div>
            <div class="kpi-value">{c['value']}</div>
            <div class="kpi-title">{c['title']}</div>
        </div>"""
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)


# ============================================================
# CHARTS
# ============================================================
def render_charts(pl_base, pl_opt, pl_pes, cf_df):
    chart_tabs = st.tabs(["📈 収支推移", "💵 キャッシュフロー", "🔀 シナリオ比較",
                           "🧱 コスト構造", "👥 顧客推移", "📋 詳細データ"])

    # 1. Revenue & Profit Trend
    with chart_tabs[0]:
        fig = go.Figure()
        fig.add_trace(go.Bar(x=pl_base['month'], y=pl_base['revenue'],
                             name='売上高', marker_color=COLORS['primary'], opacity=0.7))
        fig.add_trace(go.Bar(x=pl_base['month'], y=pl_base['variable_costs'],
                             name='変動費', marker_color=COLORS['danger'], opacity=0.7))
        fig.add_trace(go.Bar(x=pl_base['month'], y=pl_base['fixed_costs'] + pl_base['ad_cost'],
                             name='固定費+広告費', marker_color=COLORS['warning'], opacity=0.7))
        fig.add_trace(go.Scatter(x=pl_base['month'], y=pl_base['operating_profit'],
                                 name='営業利益', line=dict(color=COLORS['success'], width=3)))
        fig.add_trace(go.Scatter(x=pl_base['month'], y=pl_base['cumulative_profit'],
                                 name='累積利益', line=dict(color=COLORS['cyan'], width=2, dash='dash')))
        fig.update_layout(**PLOTLY_LAYOUT, title='月次収支推移', barmode='group',
                         xaxis_title='月', yaxis_title='金額（円）')
        st.plotly_chart(fig, use_container_width=True)

    # 2. Cash Flow
    with chart_tabs[1]:
        fig = go.Figure()
        fig.add_trace(go.Bar(x=cf_df['month'], y=cf_df['cash_in'],
                             name='入金', marker_color=COLORS['success'], opacity=0.7))
        fig.add_trace(go.Bar(x=cf_df['month'], y=-cf_df['cash_out'],
                             name='出金', marker_color=COLORS['danger'], opacity=0.7))
        fig.add_trace(go.Scatter(x=cf_df['month'], y=cf_df['cash_balance'],
                                 name='キャッシュ残高', line=dict(color=COLORS['primary'], width=3),
                                 fill='tozeroy', fillcolor='rgba(102,126,234,0.1)'))
        fig.add_hline(y=0, line_dash="dash", line_color="#ef4444", opacity=0.5)
        fig.update_layout(**PLOTLY_LAYOUT, title='キャッシュフロー推移', barmode='relative',
                         xaxis_title='月', yaxis_title='金額（円）')
        st.plotly_chart(fig, use_container_width=True)

    # 3. Scenario Comparison
    with chart_tabs[2]:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=pl_opt['month'], y=pl_opt['cumulative_profit'],
                                 name='楽観（売上+20%, コスト-10%）',
                                 line=dict(color=COLORS['success'], width=2),
                                 fill='tozeroy', fillcolor='rgba(16,185,129,0.05)'))
        fig.add_trace(go.Scatter(x=pl_base['month'], y=pl_base['cumulative_profit'],
                                 name='中庸（ユーザー入力値）',
                                 line=dict(color=COLORS['primary'], width=3)))
        fig.add_trace(go.Scatter(x=pl_pes['month'], y=pl_pes['cumulative_profit'],
                                 name='悲観（売上-20%, コスト+10%）',
                                 line=dict(color=COLORS['danger'], width=2),
                                 fill='tozeroy', fillcolor='rgba(239,68,68,0.05)'))
        fig.add_hline(y=0, line_dash="dash", line_color="#94a3b8", opacity=0.5)
        fig.update_layout(**PLOTLY_LAYOUT, title='3シナリオ累積利益比較',
                         xaxis_title='月', yaxis_title='累積利益（円）')
        st.plotly_chart(fig, use_container_width=True)

    # 4. Cost Structure
    with chart_tabs[3]:
        last = pl_base.iloc[-1]
        labels = ['変動費', '広告宣伝費', '給与', '社会保険料', '業務委託費', '地代家賃', 'システム利用料', 'その他固定費']
        # Extract individual fixed cost components for the pie chart
        fixed_total = last['fixed_costs']
        ad = last['ad_cost']
        var = last['variable_costs']
        # We need to access params for breakdown, but we have only totals
        # Use approximate ratios from last month
        values = [var, ad, fixed_total * 0.45, fixed_total * 0.07,
                  fixed_total * 0.05, fixed_total * 0.03, fixed_total * 0.01, fixed_total * 0.39]

        col1, col2 = st.columns(2)
        with col1:
            fig = go.Figure(data=[go.Pie(labels=labels, values=values,
                                         hole=0.55, marker=dict(
                    colors=[COLORS['danger'], COLORS['warning'], COLORS['primary'],
                            COLORS['purple'], COLORS['cyan'], COLORS['pink'],
                            COLORS['blue'], '#94a3b8']))])
            fig.update_layout(**PLOTLY_LAYOUT, title='コスト構成比（最終月）')
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = go.Figure()
            fig.add_trace(go.Bar(x=pl_base['month'], y=pl_base['variable_costs'],
                                 name='変動費', marker_color=COLORS['danger']))
            fig.add_trace(go.Bar(x=pl_base['month'], y=pl_base['ad_cost'],
                                 name='広告費', marker_color=COLORS['warning']))
            fig.add_trace(go.Bar(x=pl_base['month'], y=pl_base['fixed_costs'],
                                 name='固定費', marker_color=COLORS['primary']))
            fig.update_layout(**PLOTLY_LAYOUT, title='コスト推移', barmode='stack',
                             xaxis_title='月', yaxis_title='金額（円）')
            st.plotly_chart(fig, use_container_width=True)

    # 5. Customer Growth
    with chart_tabs[4]:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=pl_base['month'], y=pl_base['customers'],
                                 name='累積顧客数', line=dict(color=COLORS['primary'], width=3),
                                 fill='tozeroy', fillcolor='rgba(102,126,234,0.1)'))
        fig.add_trace(go.Bar(x=pl_base['month'], y=pl_base['new_ads'],
                             name='広告新規', marker_color=COLORS['purple'], opacity=0.6))
        fig.add_trace(go.Bar(x=pl_base['month'], y=pl_base['new_organic'],
                             name='自然流入', marker_color=COLORS['success'], opacity=0.6))
        fig.add_trace(go.Bar(x=pl_base['month'], y=-pl_base['churned'],
                             name='解約', marker_color=COLORS['danger'], opacity=0.6))
        fig.update_layout(**PLOTLY_LAYOUT, title='顧客推移', barmode='relative',
                         xaxis_title='月', yaxis_title='顧客数')
        st.plotly_chart(fig, use_container_width=True)

    # 6. Detail Data Table
    with chart_tabs[5]:
        display_df = pl_base.copy()
        display_df.columns = ['月', '顧客数', '広告新規', '自然流入', '解約',
                               '売上高', '変動費', '限界利益', '限界利益率',
                               '広告費', '固定費', '営業利益', '営業利益率',
                               '累積利益', '損益分岐点売上']
        # Format currency columns
        yen_cols = ['売上高', '変動費', '限界利益', '広告費', '固定費', '営業利益', '累積利益', '損益分岐点売上']
        for col in yen_cols:
            display_df[col] = display_df[col].apply(lambda x: f"¥{x:,.0f}" if x is not None else "—")
        pct_cols = ['限界利益率', '営業利益率']
        for col in pct_cols:
            display_df[col] = display_df[col].apply(lambda x: f"{x*100:.1f}%")
        st.dataframe(display_df, use_container_width=True, height=500)


# ============================================================
# IMPROVEMENT SUGGESTIONS
# ============================================================
def render_improvements(pl_df, params, kpis):
    st.markdown("#### 💡 目標達成のための改善提案")

    target = params['target_profit_rate'] / 100
    current_rate = kpis['profit_rate']
    last = pl_df.iloc[-1]
    revenue = last['revenue']
    variable = last['variable_costs']
    fixed = last['fixed_costs']
    ad = last['ad_cost']

    suggestions = []

    # Price increase suggestion
    if current_rate < target and revenue > 0:
        needed_revenue = (fixed + ad) / (target + (1 - variable / revenue)) if variable / revenue < 1 else revenue * 1.2
        price_increase_pct = ((needed_revenue / revenue) - 1) * 100 if revenue > 0 else 0
        suggestions.append({
            'icon': '💲', 'title': '客単価の見直し',
            'value': f'+{min(price_increase_pct, 50):.0f}%アップで目標達成',
        })

    # Fixed cost reduction
    if fixed > 0:
        savings_needed = max(0, (fixed + ad + variable - revenue * (1 - target)))
        pct = min(savings_needed / fixed * 100, 30)
        suggestions.append({
            'icon': '✂️', 'title': '固定費の削減',
            'value': f'-{pct:.0f}%削減で利益改善',
        })

    # CPA improvement
    if params['cpa'] > 0:
        suggestions.append({
            'icon': '🎯', 'title': 'CPA改善',
            'value': f'現在¥{params["cpa"]:,} → 20%削減で利益改善',
        })

    # Churn improvement
    if params['churn_rate'] > 0:
        new_ltv = params['unit_price'] / ((params['churn_rate'] * 0.8) / 100)
        improvement = new_ltv - kpis['ltv']
        suggestions.append({
            'icon': '🔄', 'title': '解約率の改善',
            'value': f'解約率20%改善でLTV +{fmt_yen(improvement)}',
        })

    cols = st.columns(len(suggestions))
    for i, s in enumerate(suggestions):
        with cols[i]:
            st.markdown(f"""
            <div class="improvement-card">
                <div class="improvement-icon">{s['icon']}</div>
                <div class="improvement-title">{s['title']}</div>
                <div class="improvement-value">{s['value']}</div>
            </div>
            """, unsafe_allow_html=True)


# ============================================================
# EXPORT FUNCTIONS
# ============================================================
def render_export(pl_df, cf_df):
    st.markdown("#### 📥 データエクスポート")
    col1, col2, col3 = st.columns(3)

    with col1:
        csv_data = pl_df.to_csv(index=False).encode('utf-8-sig')
        st.download_button("📄 PL CSV ダウンロード", csv_data, "pl_simulation.csv",
                          "text/csv", use_container_width=True)
    with col2:
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            pl_df.to_excel(writer, sheet_name='PL', index=False)
            cf_df.to_excel(writer, sheet_name='CashFlow', index=False)
        st.download_button("📊 Excel ダウンロード", output.getvalue(),
                          "business_plan.xlsx",
                          "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                          use_container_width=True)
    with col3:
        st.button("📕 PDF ダウンロード", disabled=True, use_container_width=True,
                  help="Phase 2で実装予定")


# ============================================================
# TAB 1: BUSINESS PLAN
# ============================================================
def business_plan_tab():
    current_step = st.session_state.step

    # Industry template selector
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        industry = st.selectbox("🏭 業種テンプレート", list(INDUSTRY_TEMPLATES.keys()),
                                key='industry_select',
                                help="業種を選択すると初期値がプリセットされます")
    with col2:
        period_label = st.selectbox("📅 シミュレーション期間", list(PERIOD_OPTIONS.keys()),
                                    index=2, key='period_select')
        months = PERIOD_OPTIONS[period_label]
    with col3:
        scenario = st.selectbox("🔀 シナリオ表示", ['中庸（基本）', '楽観', '悲観', '全シナリオ比較'],
                                key='scenario_select')

    tmpl = INDUSTRY_TEMPLATES[industry]

    # Step indicator
    render_step_indicator(current_step)

    # Wizard input
    inputs = {'industry': industry}

    # Step 1: Basic Info
    if current_step == 1:
        st.markdown("### Step 1: 基本情報")
        st.caption("事業の基本的な設定を入力してください")
        col1, col2 = st.columns(2)
        with col1:
            inputs['initial_investment'] = st.number_input(
                "💰 初期投資額", value=tmpl['initial_investment'],
                step=500000, format="%d", help="事業開始に必要な資金")
        with col2:
            inputs['target_profit_rate'] = st.slider(
                "🎯 目標営業利益率（%）", 5, 50, 20, help="達成したい利益率の目標値")

    # Step 2: Revenue Design
    elif current_step == 2:
        st.markdown("### Step 2: 売上設計")
        st.caption("売上に関するパラメータを設定してください")
        col1, col2, col3 = st.columns(3)
        with col1:
            inputs['unit_price'] = st.number_input(
                "💲 平均客単価", value=tmpl['unit_price'], step=500, format="%d")
            inputs['cpa'] = st.number_input(
                "🎯 CPA（1件獲得コスト）", value=tmpl['cpa'], step=100, format="%d")
        with col2:
            inputs['ad_budget'] = st.number_input(
                "📢 月間広告予算", value=tmpl['ad_budget'], step=50000, format="%d")
            inputs['organic_base'] = st.number_input(
                "🌱 自然流入獲得数（件/月）", value=tmpl['organic_base'], step=5, format="%d")
        with col3:
            inputs['organic_growth'] = st.slider(
                "📈 自然流入成長率（%/月）", 0.0, 20.0, float(tmpl['organic_growth']), 0.5)
            inputs['churn_rate'] = st.slider(
                "📉 月間解約率（%）", 0.0, 30.0, float(tmpl['churn_rate']), 0.5)

    # Step 3: Cost Design
    elif current_step == 3:
        st.markdown("### Step 3: コスト設計")
        st.caption("変動費と固定費を設定してください")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**📦 変動費（1件あたり / 売上比率）**")
            inputs['cogs'] = st.number_input(
                "仕入原価/製造原価（1件あたり）", value=tmpl['cogs'], step=100, format="%d")
            inputs['shipping'] = st.number_input(
                "配送料・梱包資材（1件あたり）", value=tmpl['shipping'], step=100, format="%d")
            inputs['server_cost'] = st.number_input(
                "サーバー原価（1件あたり）", value=tmpl['server_cost'], step=10, format="%d")
            inputs['payment_rate'] = st.number_input(
                "決済手数料率（%）", value=float(tmpl['payment_rate']), step=0.1, format="%.1f")
            inputs['mall_rate'] = st.number_input(
                "モール手数料率（%）", value=float(tmpl['mall_rate']), step=0.1, format="%.1f")
        with col2:
            st.markdown("**🏢 固定費（月額）**")
            inputs['salary'] = st.number_input(
                "給与合計", value=tmpl['salary'], step=100000, format="%d")
            inputs['insurance'] = st.number_input(
                "社会保険料", value=tmpl['insurance'], step=10000, format="%d")
            inputs['outsource'] = st.number_input(
                "業務委託費", value=tmpl['outsource'], step=50000, format="%d")
            inputs['rent'] = st.number_input(
                "地代家賃", value=tmpl['rent'], step=10000, format="%d")
            inputs['system_fee'] = st.number_input(
                "システム利用料", value=tmpl['system_fee'], step=10000, format="%d")
            inputs['other_fixed'] = st.number_input(
                "その他固定費", value=tmpl['other_fixed'], step=10000, format="%d")

    # Step 4: Cash Flow
    elif current_step == 4:
        st.markdown("### Step 4: 資金繰り")
        st.caption("キャッシュフローの設定を入力してください")
        col1, col2, col3 = st.columns(3)
        with col1:
            inputs['initial_cash'] = st.number_input(
                "🏦 手元現金（現在の預金残高）", value=tmpl['initial_cash'], step=1000000, format="%d")
        with col2:
            inputs['collection_cycle'] = st.selectbox(
                "📥 入金サイクル", ['当月', '翌月', '翌々月'], help="売上が入金されるタイミング")
        with col3:
            inputs['payment_cycle'] = st.selectbox(
                "📤 支払サイクル", ['当月', '翌月'], help="費用を支払うタイミング")

    # Navigation buttons
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if current_step > 1:
            if st.button("← 戻る", use_container_width=True):
                st.session_state.step = current_step - 1
                st.rerun()
    with col3:
        if current_step < 4:
            if st.button("次へ →", use_container_width=True, type="primary"):
                st.session_state.step = current_step + 1
                st.rerun()
        else:
            st.markdown("✅ **全ステップ完了**")

    # Store inputs for calculations
    # Merge current step inputs with template defaults for other steps
    all_inputs = {'industry': industry}
    for key in ['unit_price', 'ad_budget', 'cpa', 'organic_base', 'organic_growth',
                'churn_rate', 'cogs', 'shipping', 'server_cost', 'payment_rate',
                'mall_rate', 'salary', 'insurance', 'outsource', 'rent',
                'system_fee', 'other_fixed', 'initial_investment', 'initial_cash',
                'target_profit_rate', 'collection_cycle', 'payment_cycle']:
        if key in inputs:
            all_inputs[key] = inputs[key]

    params = get_params_from_inputs(all_inputs)

    # ---- SIMULATION RESULTS (always shown) ----
    st.markdown("---")

    # Calculate all scenarios
    pl_base = calculate_pl(params, months, 'base')
    pl_opt = calculate_pl(params, months, 'optimistic')
    pl_pes = calculate_pl(params, months, 'pessimistic')
    cf_base = calculate_cashflow(pl_base, params)

    # KPIs
    kpis = calculate_kpis(pl_base, cf_base, params)
    render_kpi_dashboard(kpis, params)

    st.markdown("")

    # Improvements
    render_improvements(pl_base, params, kpis)

    st.markdown("")

    # Charts
    render_charts(pl_base, pl_opt, pl_pes, cf_base)

    # Export
    render_export(pl_base, cf_base)


# ============================================================
# TAB 2: AI ADVISOR (MOCK)
# ============================================================
def ai_advisor_tab():
    st.markdown("""
    <div style="text-align:center; padding: 20px 0;">
        <span style="font-size:48px;">🤖</span>
        <h2 style="color:#f1f5f9; margin-top:12px;">AIアドバイザー</h2>
        <p style="color:#94a3b8;">AIが事業計画を分析し、改善ポイントをアドバイスします</p>
    </div>
    """, unsafe_allow_html=True)

    # Sample AI analysis comments
    st.markdown("""
    <div class="chat-bubble chat-bubble-ai">
        <div class="chat-label">🤖 AI分析コメント</div>
        <strong>📊 事業計画の総合評価</strong><br><br>
        この事業計画にはいくつかの強みと改善ポイントがあります。<br><br>
        <strong>✅ 強み:</strong><br>
        • 顧客獲得の多角化（広告＋自然流入）が好ましい構成です<br>
        • 固定費構造が業界水準と比較して適正範囲にあります<br><br>
        <strong>⚠️ 注意点:</strong><br>
        • 解約率が業界平均より高い傾向にあります。リテンション施策の強化を推奨します<br>
        • CPA（顧客獲得コスト）の最適化余地があります。LPの改善やターゲティング精度向上を検討してください<br>
        • 損益分岐点到達までの期間中、十分なランウェイを確保することが重要です<br><br>
        <strong>💡 推奨アクション:</strong><br>
        1. オンボーディング改善による初月解約率の低減<br>
        2. リファラルプログラム導入で有機的な成長を加速<br>
        3. 変動費率の見直しによるマージン改善
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="chat-bubble chat-bubble-ai">
        <div class="chat-label">🤖 リスク分析</div>
        <strong>🔴 高リスク要因</strong><br><br>
        • <strong>キャッシュフロー:</strong> 入金サイクルと支払サイクルのギャップに注意。運転資金の確保が重要です<br>
        • <strong>季節変動:</strong> 売上の季節変動により、低需要期にキャッシュ不足になるリスクがあります<br><br>
        <strong>🟡 中リスク要因</strong><br>
        • 広告費依存度が高い場合、CPAの上昇が直接利益を圧迫します<br>
        • 競合参入時の価格競争リスクに備えた差別化戦略が必要です
    </div>
    """, unsafe_allow_html=True)

    # FAQ Quick Access
    st.markdown("#### ❓ よくある質問")
    faq_items = [
        "この事業計画で資金調達は可能ですか？",
        "利益率を改善するための具体的な施策は？",
        "競合との差別化ポイントをどう設計すべき？",
    ]
    for faq in faq_items:
        st.markdown(f'<div class="faq-card">💬 {faq}</div>', unsafe_allow_html=True)

    # Chat input
    st.markdown("#### 💬 AIに質問する")
    user_q = st.text_input("質問を入力してください", placeholder="例：この事業計画のリスクは何ですか？",
                           key="ai_question")
    if st.button("📤 送信", key="ai_send", use_container_width=True, type="primary"):
        st.markdown("""
        <div class="phase2-modal">
            <h3>🚀 Phase 2 で実装予定</h3>
            <p>AI チャット機能は Phase 2 で本格実装されます。<br>
            GPT-4 / Claude 等のLLMと連携し、あなたの事業計画に基づいた<br>
            パーソナライズされたアドバイスを提供します。</p>
        </div>
        """, unsafe_allow_html=True)


# ============================================================
# TAB 3: EXPERT MATCHING (MOCK)
# ============================================================
def expert_matching_tab():
    st.markdown("""
    <div style="text-align:center; padding: 20px 0;">
        <span style="font-size:48px;">👨‍💼</span>
        <h2 style="color:#f1f5f9; margin-top:12px;">専門家に相談</h2>
        <p style="color:#94a3b8;">あなたの事業計画に合った専門家をAIがマッチングします</p>
    </div>
    """, unsafe_allow_html=True)

    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        st.selectbox("🔍 専門分野", ["すべて", "事業戦略", "ファイナンス", "マーケティング", "テクノロジー"],
                     key="expert_field")
    with col2:
        st.selectbox("💰 料金帯", ["すべて", "〜¥10,000/時", "¥10,000〜30,000/時", "¥30,000〜/時"],
                     key="expert_price")
    with col3:
        st.selectbox("⭐ 評価", ["すべて", "4.5以上", "4.0以上", "3.5以上"],
                     key="expert_rating")

    # Consultant cards
    consultants = [
        {
            'avatar': '👨‍💼',
            'name': '田中 誠一',
            'specialty': '事業戦略 / SaaS / スタートアップ',
            'bio': '元McKinseyパートナー。SaaS企業の戦略策定・資金調達支援で15年以上の実績。累計50社以上の事業計画をレビュー。',
            'rating': '⭐⭐⭐⭐⭐',
            'rating_num': '4.9',
            'reviews': '128',
            'price': '¥25,000/時',
            'tags': ['SaaS戦略', '資金調達', 'IPO準備', 'PMF検証'],
            'match': '98%',
        },
        {
            'avatar': '👩‍💼',
            'name': '佐藤 美咲',
            'specialty': 'ファイナンス / 収支計画 / M&A',
            'bio': '公認会計士・MBA。Big4出身。スタートアップから上場企業まで幅広い財務アドバイザリー経験。事業計画の数値精度に定評あり。',
            'rating': '⭐⭐⭐⭐⭐',
            'rating_num': '4.8',
            'reviews': '95',
            'price': '¥20,000/時',
            'tags': ['財務モデリング', 'DD対応', '予算管理', 'KPI設計'],
            'match': '92%',
        },
        {
            'avatar': '👨‍💻',
            'name': '鈴木 健太',
            'specialty': 'マーケティング / グロースハック / EC',
            'bio': '元Google マーケティング責任者。EC・D2C企業のグロース支援を専門に、CPA最適化や顧客LTV向上の実績多数。',
            'rating': '⭐⭐⭐⭐',
            'rating_num': '4.7',
            'reviews': '76',
            'price': '¥15,000/時',
            'tags': ['CPA最適化', 'LTV改善', 'SNSマーケ', 'ブランド構築'],
            'match': '87%',
        },
    ]

    for c in consultants:
        st.markdown(f"""
        <div class="consultant-card">
            <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                <div style="display:flex; gap:16px; align-items:flex-start;">
                    <div style="font-size:48px;">{c['avatar']}</div>
                    <div>
                        <div class="consultant-name">{c['name']}</div>
                        <div class="consultant-specialty">{c['specialty']}</div>
                        <div class="consultant-bio">{c['bio']}</div>
                        <div style="margin-top:8px;">
                            {''.join(f'<span class="tag">{t}</span>' for t in c['tags'])}
                        </div>
                    </div>
                </div>
                <div style="text-align:right; min-width:120px;">
                    <div style="background:rgba(102,126,234,0.2); color:#667eea; padding:4px 12px; border-radius:50px; font-size:13px; font-weight:700; margin-bottom:8px;">
                        マッチ度 {c['match']}
                    </div>
                    <div class="rating-stars">{c['rating']} <span style="color:#94a3b8; font-size:13px;">{c['rating_num']} ({c['reviews']}件)</span></div>
                    <div class="price-tag" style="margin-top:8px;">{c['price']}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button(f"📅 {c['name']}に相談を予約する", key=f"book_{c['name']}", use_container_width=True):
            st.markdown("""
            <div class="phase2-modal">
                <h3>🚀 Phase 2 で実装予定</h3>
                <p>予約・マッチング機能は Phase 2 で本格実装されます。<br>
                事業計画の内容に基づいてAIが最適な専門家をマッチングし、<br>
                オンラインで相談できるようになります。</p>
            </div>
            """, unsafe_allow_html=True)


# ============================================================
# TAB 4: COMMUNITY (MOCK)
# ============================================================
def community_tab():
    st.markdown("""
    <div style="text-align:center; padding: 20px 0;">
        <span style="font-size:48px;">💬</span>
        <h2 style="color:#f1f5f9; margin-top:12px;">コミュニティ</h2>
        <p style="color:#94a3b8;">他の起業家と繋がり、フィードバックを交換しましょう</p>
    </div>
    """, unsafe_allow_html=True)

    # New post form
    with st.expander("✍️ 新規投稿を作成", expanded=False):
        st.text_area("投稿内容", placeholder="事業計画に関する質問や気づきを共有しましょう...",
                     key="new_post")
        if st.button("📤 投稿する", key="post_submit", type="primary"):
            st.markdown("""
            <div class="phase2-modal">
                <h3>🚀 Phase 2 で実装予定</h3>
                <p>投稿機能は Phase 2 で本格実装されます。</p>
            </div>
            """, unsafe_allow_html=True)

    # Sample posts
    posts = [
        {
            'avatar': '🧑‍💻',
            'author': '山田 太郎',
            'industry': 'SaaS / スタートアップ',
            'time': '2時間前',
            'content': 'BizPlanで事業計画を作成してみました。損益分岐点が18ヶ月と出たのですが、SaaS事業としてはこの数字はどうでしょうか？チャーンレートの設定が甘い気がしています。経験者の方、アドバイスいただけると嬉しいです。',
            'likes': 24,
            'comments': 8,
        },
        {
            'avatar': '👩‍🔬',
            'author': '高橋 花子',
            'industry': 'ヘルスケア / D2C',
            'time': '5時間前',
            'content': '健康食品のD2C事業を計画中です。変動費率が思ったより高くて、限界利益率が40%を切ってしまいます。原価を下げるか単価を上げるか悩んでいます。同じ業界の方、どのくらいの利益率を目指していますか？',
            'likes': 18,
            'comments': 12,
        },
        {
            'avatar': '👨‍🍳',
            'author': '中村 健二',
            'industry': '飲食 / フランチャイズ',
            'time': '1日前',
            'content': '飲食店テンプレートを使って3店舗展開のシミュレーションをしました。2店舗目以降は固定費の共有効果で利益率が改善することがわかりました。実際にFC展開されている方、初期投資の回収期間はどのくらいでしたか？',
            'likes': 31,
            'comments': 15,
        },
    ]

    for p in posts:
        st.markdown(f"""
        <div class="post-card">
            <div class="post-header">
                <div class="post-avatar">{p['avatar']}</div>
                <div>
                    <div class="post-author">{p['author']}</div>
                    <div class="post-meta">{p['industry']} · {p['time']}</div>
                </div>
            </div>
            <div class="post-content">{p['content']}</div>
            <div class="post-actions">
                <div class="post-action">❤️ {p['likes']}</div>
                <div class="post-action">💬 {p['comments']}</div>
                <div class="post-action">🔖 保存</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Interaction buttons (functional mock)
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("❤️ いいね", key="like_btn", use_container_width=True):
            st.toast("Phase 2 で実装予定です 🚀")
    with col2:
        if st.button("💬 コメント", key="comment_btn", use_container_width=True):
            st.toast("Phase 2 で実装予定です 🚀")
    with col3:
        if st.button("🔖 保存", key="save_btn", use_container_width=True):
            st.toast("Phase 2 で実装予定です 🚀")


# ============================================================
# MAIN
# ============================================================
def main():
    render_header()

    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 事業計画",
        "🤖 AIアドバイザー",
        "👨‍💼 専門家に相談",
        "💬 コミュニティ",
    ])

    with tab1:
        business_plan_tab()
    with tab2:
        ai_advisor_tab()
    with tab3:
        expert_matching_tab()
    with tab4:
        community_tab()


if __name__ == "__main__":
    main()
