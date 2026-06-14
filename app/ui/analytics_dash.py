import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from app.data.mock_analytics import generate_mock_history, get_mock_analytics_summary, get_category_breakdown
from app.data.product_catalog import get_products


def render_analytics():
    st.markdown("<h2 class='heading-premium'>📊 Analytics Dashboard</h2>", unsafe_allow_html=True)
    st.caption("Demo analytics for Strategy & Operations review. Shows mock historical data + live session data.")

    tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "🏆 Top Products", "🔄 Conversion Funnel", "📅 Daily Activity"])

    mock_events = generate_mock_history(days=30)
    live_events = [
        e for e in st.session_state.analytics_events
        if e.get("event_type") not in ("user_message",)
    ]
    all_events = mock_events + live_events
    summary = get_mock_analytics_summary(all_events)

    with tab1:
        _render_overview(summary, mock_events, live_events, all_events)

    with tab2:
        _render_top_products(summary)

    with tab3:
        _render_funnel(summary)

    with tab4:
        _render_daily_activity(summary)


def _render_overview(summary, mock_events, live_events, all_events):
    kpis = [
        ("Total Events", summary.get("total_events", 0), "📊", "up", "+12%"),
        ("Page Views", summary.get("page_views", 0), "👁️", "up", "+8%"),
        ("Cart Adds", summary.get("cart_adds", 0), "🛒", "up", "+15%"),
        ("Conversion Rate", f"{summary.get('conversion_rate', 0)}%", "📈", "up", "+2.3%"),
        ("Orders Placed", summary.get("orders", 0), "🎯", "up", "+5%"),
        ("FAQs Asked", summary.get("faqs", 0), "❓", "down", "-3%"),
    ]

    html = '<div class="kpi-grid">'
    for label, value, icon, trend, change in kpis:
        trend_cls = "trend-up" if trend == "up" else "trend-down"
        trend_icon = "↑" if trend == "up" else "↓"
        html += f"""
        <div class="kpi-card">
            <div class="kpi-header">
                <span class="kpi-icon">{icon}</span>
                {label}
            </div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-trend {trend_cls}">{trend_icon} {change} vs last period</div>
        </div>"""
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

    st.divider()
    st.markdown("### Category Breakdown")

    cat_counts = get_category_breakdown(all_events)
    if cat_counts:
        fig = px.pie(
            values=list(cat_counts.values()),
            names=list(cat_counts.keys()),
            title="Product Interest by Category",
            color_discrete_sequence=px.colors.sequential.Oranges_r,
            hole=0.4,
        )
        fig.update_traces(textposition="inside", textinfo="percent+label")
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            annotations=[dict(text="Categories", x=0.5, y=0.5, font_size=14, showarrow=False)],
        )
        st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.markdown("### Live Session Events")
    if live_events:
        df = pd.DataFrame(live_events)
        st.dataframe(df[["event_type", "product_id", "timestamp"]], use_container_width=True, hide_index=True)
    else:
        st.info("No live events yet. Interact with the assistant to see live data!")


def _render_top_products(summary):
    top = summary.get("top_products", [])
    if top:
        products = {p.id: p.name for p in get_products()}
        df = pd.DataFrame(
            [(products.get(pid, pid), count) for pid, count in top],
            columns=["Product", "Views + Adds"],
        )
        fig = px.bar(
            df, x="Views + Adds", y="Product", orientation="h",
            title="Top 10 Most Viewed / Added Products",
            color="Views + Adds",
            color_continuous_scale="Oranges",
            text_auto=True,
        )
        fig.update_traces(marker=dict(line=dict(width=0)))
        fig.update_layout(
            yaxis={"categoryorder": "total ascending"},
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_family="Inter",
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Not enough data yet.")


def _render_funnel(summary):
    stages = ["Page Views", "Cart Adds", "Checkouts", "Orders Placed"]
    values = [
        summary.get("page_views", 0),
        summary.get("cart_adds", 0),
        summary.get("checkouts", 0),
        summary.get("orders", 0),
    ]
    fig = go.Figure()
    fig.add_trace(go.Funnel(
        y=stages,
        x=values,
        textposition="inside",
        textinfo="value+percent previous",
        marker={"color": ["#FFD4A8", "#FFC080", "#E8964B", "#1B4332"]},
    ))
    fig.update_layout(
        title="Conversion Funnel (30-Day)",
        height=400,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font_family="Inter",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Key Metrics")
    col1, col2, col3 = st.columns(3)
    with col1:
        browse_to_cart = round((summary.get("cart_adds", 0) / max(summary.get("page_views", 1), 1)) * 100, 1)
        st.metric("Browse → Cart Rate", f"{browse_to_cart}%")
    with col2:
        cart_to_checkout = round((summary.get("checkouts", 0) / max(summary.get("cart_adds", 1), 1)) * 100, 1)
        st.metric("Cart → Checkout Rate", f"{cart_to_checkout}%")
    with col3:
        checkout_to_order = round((summary.get("orders", 0) / max(summary.get("checkouts", 1), 1)) * 100, 1)
        st.metric("Checkout → Order Rate", f"{checkout_to_order}%")


def _render_daily_activity(summary):
    daily = summary.get("daily_activity", [])
    if daily:
        df = pd.DataFrame(daily, columns=["Date", "Events"])
        fig = px.area(
            df, x="Date", y="Events",
            title="Daily Activity (30 Days)",
            markers=True,
            color_discrete_sequence=["#1B4332"],
        )
        fig.update_traces(
            line=dict(width=2),
            fill="tozeroy",
            fillcolor="rgba(27, 67, 50, 0.1)",
        )
        fig.update_layout(
            xaxis_tickangle=-45,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_family="Inter",
            showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No activity data yet.")
