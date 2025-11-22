import streamlit as st
import pandas as pd
import subprocess
import json
import re
import os
import platform
import matplotlib.pyplot as plt
from typing import List, Dict

# --- PAGE CONFIG ---
st.set_page_config(page_title="Library Shelf Manager", layout="wide", page_icon="📚")

# RESPONSIVE GLOBAL CSS 

st.markdown("""
<style>
.main .block-container {
    max-width: 1200px;
    padding: 1.4rem 1.4rem 2rem 1.4rem;
}
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR PAGE SWITCHING ---
if "page" not in st.session_state:
    st.session_state.page = "home"

home_clicked = st.sidebar.button("🏠 Home")
sim_clicked = st.sidebar.button("📘 Simulation")

if home_clicked:
    st.session_state.page = "home"
elif sim_clicked:
    st.session_state.page = "simulation"


# 🏠 HOME PAGE
if st.session_state.page == "home":
    st.markdown(
    """
    <style>
        /* Animate smooth gradient flow */
        @keyframes gradientFlow {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Main gradient title */
        .main-title {
            font-size: 2.6rem;
            font-weight: 800;
            color: transparent;
            background: linear-gradient(90deg, #00f5ff, #ff00c8, #8b5cf6, #00f5ff);
            background-size: 300% 300%;
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: gradientFlow 6s ease infinite;
            text-shadow: 0 0 20px rgba(255, 0, 200, 0.3);
            letter-spacing: 1px;
            text-align: center;
            margin-bottom: 1rem;
        }

        /* Responsive scaling for smaller screens */
        @media (max-width: 768px) {
            .main-title {
                font-size: 2rem;
            }
        }
    </style>

    <div class="main-title">
        Library Shelf Manager
    </div>
    """,
    unsafe_allow_html=True
    )

    st.markdown("""
    <style>
    /* --- Custom LRU Info Box --- */
    .lru-info-box {
        background: rgba(25, 35, 45, 0.85);
        border: 1px solid rgba(0, 255, 255, 0.1);
        box-shadow: 0 0 25px rgba(0, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1.2rem;
        color: #ededed;
        font-size: 1rem;
        line-height: 1.6;
        transition: 0.3s ease;
    }
    .lru-info-box:hover {
        border-color: #00b4d8;
        background: rgba(0, 180, 216, 0.08);
        box-shadow: 0 0 18px rgba(0, 180, 216, 0.2);
    }
    </style>
    """, unsafe_allow_html=True)
     
    # --- HEADER STYLE ---
    st.markdown(
    """
    <style>
        .section-heading {
            font-size: 1.6rem;
            font-weight: 700;
            color: transparent;
            background: linear-gradient(90deg, #00f5ff, #ff00c8, #8b5cf6);

            -webkit-background-clip: text;         /* Required for gradient text */
            background-clip: text;
            -webkit-text-fill-color: transparent;  /* Ensures no white overlay */
            text-shadow: 0 0 10px rgba(0, 224, 255, 0.3);
            margin-bottom: 0.8rem;
            letter-spacing: 0.5px;
        }
    </style>
    """,
    unsafe_allow_html=True
    )

    # --- APPLY STYLING ---
    st.markdown('<h3 class="section-heading">About</h3>', unsafe_allow_html=True)

    st.markdown("""
    <div class="lru-info-box">
    <p style="font-size:1.05rem; line-height:1.9; color:#e8e8e8;">
        <b style="color:#5ee7ff;">LRU</b> stands for <b>Least Recently Used</b>. 
        It is a simple and effective way an Operating System manages memory efficiently. 
        When the memory (or <span style="color:#eab308;">shelf</span>) is full, and a new page (or <span style="color:#eab308;">book</span>) 
        is requested, the system removes the one that hasn’t been used for the longest time.
    </p>

    <p style="margin-top:10px; color:#e2e2e2;">
        In short: <span style="color:#00c2ff;">keep what’s used recently</span>, 
        and <span style="color:#ff7b7b;">replace what hasn’t been used</span>.
    </p>

    <p style="font-style:italic; color:#d1d1d1; margin-top:10px;">
        📘 Example: If the shelf holds only <b>3 books</b> — A, B, and C — 
        and a new book D arrives, the book you haven’t read for the longest time is 
        <span style="color:#ffb84d;">evicted</span> to make space for D.
    </p>
    </div>
    """, unsafe_allow_html=True)
      
    st.markdown(
    """
    <style>
        .features-heading {
            font-size: 1.5rem;
            font-weight: 700;
            color: transparent;
            background: linear-gradient(90deg, #00f5ff, #ff00c8, #8b5cf6);
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 0 10px rgba(255, 0, 200, 0.25);
            margin-bottom: 0.8rem;
            letter-spacing: 0.5px;
        }
    </style>
    """,
    unsafe_allow_html=True
)
    
    st.markdown('<h3 class="features-heading">✨ Features</h3>', unsafe_allow_html=True)

    # --- Feature Box Content ---
    st.markdown("""
    <style>
        ul.features {
            list-style: none;
            padding-left: 0;
            font-size: 1.05rem;
            color: #e0e0e0;
            line-height: 1.9;
        }
        ul.features li {
            margin-bottom: 0.6rem;
        }
        .icon {
            margin-right: 0.6rem;
            font-size: 1.2rem;
            filter: drop-shadow(0 0 5px rgba(0,255,255,0.3));
        }
        .highlight {
            background: linear-gradient(90deg, #00f5ff, #ff00c8, #8b5cf6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700;
        }
    </style>

    <ul class="features">
        <li><span class="icon">📘</span><span class="highlight">Visual Simulation:</span> See the LRU Page Replacement steps clearly.</li>
        <li><span class="icon">⚙️</span><span class="highlight">Fast Backend:</span> Core logic is written in C++ for quick execution.</li>
        <li><span class="icon">🎨</span><span class="highlight">Interactive GUI:</span> Built with Streamlit for a clean, simple interface.</li>
        <li><span class="icon">📊</span><span class="highlight">Detailed Output:</span> Shows hits, misses, and the final shelf state after each step.</li>
        <li><span class="icon">📚</span><span class="highlight">Realistic Dataset:</span> Uses 1000+ books to mimic real-world access patterns.</li>
    </ul>
    """, unsafe_allow_html=True)
     
    st.markdown(
    """
    <style>
        .how-heading {
            font-size: 1.5rem;
            font-weight: 700;
            color: transparent;
            background: linear-gradient(90deg, #00f5ff, #ff00c8, #8b5cf6);
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 0 10px rgba(255, 0, 200, 0.25);
            margin-bottom: 0.8rem;
            letter-spacing: 0.5px;
        }
    </style>
    """,
    unsafe_allow_html=True
    )

    st.markdown('<h3 class="how-heading">⚙️ How It Works</h3>', unsafe_allow_html=True)
    

    # --- Container CSS ---
    st.markdown("""
    <style>
    .how-it-works-box {
        background: rgba(25, 35, 45, 0.85);
        border: 1px solid rgba(0, 255, 255, 0.1);
        box-shadow: 0 0 25px rgba(0, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1.8rem;
        margin-top: 1.2rem;
        color: #ededed;
        font-size: 1rem;
        line-height: 1.9;
        transition: 0.3s ease;
    }
    .how-it-works-box:hover {
        border-color: rgba(0, 212, 255, 0.6);
        background: rgba(0, 212, 255, 0.05);
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.15);
    }
    .how-it-works-box ol {
        margin: 0;
        padding-left: 1.4rem;
    }
    .how-it-works-box li {
        margin-bottom: 12px;
    }
    </style>

    <div class="how-it-works-box">
        <ol>
            <li>📘 <b style="color:#5ee7ff;">The user selects</b> a series of books representing memory requests.</li>
            <li>⚙️ <b style="color:#ffd95a;">The app simulates</b> 
                <b style="color:#9be9ff;">page replacements</b> using the 
                <b style="color:#facc15;">LRU algorithm</b> implemented in C++.
            </li>
            <li>📚 <b style="color:#a5b4fc;">Results show</b> which books (pages) stay or are replaced after each request.</li>
            <li>📊 <b style="color:#9effb0;">Visual statistics</b> — including 
                <b>hits</b>, <b>misses</b>, and the <b>final shelf state</b> — are shown for easy understanding.
            </li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

# 📘 SIMULATION PAGE
elif st.session_state.page == "simulation":

    # ---------------- HEADER ----------------
    st.markdown("""
    <style>
    .sim-heading {
        text-align:center; font-size:2rem; font-weight:700; color:transparent;
        background:linear-gradient(90deg,#ffd9a8,#f5b86b,#ffd9a8);
        -webkit-background-clip:text;
        text-shadow:0 0 10px rgba(255,200,150,0.15);
        margin-bottom:1rem;
    }
    .maple-shelf {
        background: linear-gradient(180deg,#f4e2cc 0%,#e6c79a 45%,#d9b27a 100%);
        border-radius:12px; padding:18px;
        box-shadow:inset 0 -15px 30px rgba(0,0,0,0.15),
                    0 8px 30px rgba(0,0,0,0.25);
    }
    .book-cover {
        width:120px; height:170px; border-radius:6px;
        box-shadow:0 8px 18px rgba(0,0,0,0.35);
        display:flex; flex-direction:column; justify-content:center;
        align-items:center; padding:10px; font-weight:700; color:#111;
    }
    .cover-title { font-size:13px; line-height:1.1; text-align:center; }
    .cover-author { font-size:10px; opacity:0.8; margin-top:4px; }
    .shelf-row { display:flex; gap:14px; justify-content:center; padding:12px; }
    .catalog-list { max-height:540px; overflow:auto; }
    .timeline-thumb { width:64px; height:92px; border-radius:4px;
        box-shadow:0 6px 12px rgba(0,0,0,0.28);
    }
    .stat-card {
        padding:14px; border-radius:10px;
        background:rgba(255,255,255,0.04);
        box-shadow:0 6px 22px rgba(0,0,0,0.32);
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("<h2 class='sim-heading'>Library Bookshelf Manager — Simulation</h2>",
                unsafe_allow_html=True)

    # ---------------- DATASET ----------------
    csv_path = "/Users/ansh/Desktop/ossp/books_dataset.csv"
    if not os.path.exists(csv_path):
        st.error("Dataset missing. Add books_dataset.csv to ../Dataset/")
        st.stop()

    books_df = pd.read_csv(csv_path)
    id_col = "book_id"
    title_col = "title"

    title_to_id = dict(zip(books_df[title_col].astype(str),
                           books_df[id_col].astype(str)))
    id_to_title = dict(zip(books_df[id_col].astype(str),
                           books_df[title_col].astype(str)))

    # ---------------- SETTINGS ----------------
    st.sidebar.header("🧩 Simulation Settings")
    capacity = st.sidebar.number_input("Shelf Capacity", 1, 20, 3)

    # ---------------- INPUT BUILDER ----------------
    st.markdown("### Choose Book Access Pattern")

    if "book_sequence" not in st.session_state:
        st.session_state.book_sequence = []
    if "search_query" not in st.session_state:
        st.session_state.search_query = ""

    q = st.text_input("🔎 Search book by title",
                      value=st.session_state.search_query,
                      placeholder="Start typing...")
    st.session_state.search_query = q

    book_list = books_df[title_col].astype(str).tolist()
    filtered = [b for b in book_list if q.lower() in b.lower()] if q else book_list[:40]

    sel = st.selectbox("📘 Suggestions", ["-- Select --"] + filtered)

    colA, colB, colC = st.columns([1,1,4])

    with colA:
        if st.button("Add"):
            if sel != "-- Select --":
                st.session_state.book_sequence.append(title_to_id[sel])
                st.session_state.search_query = ""
                st.rerun()

    with colB:
        if st.button("Undo"):
            if st.session_state.book_sequence:
                st.session_state.book_sequence.pop()
                st.rerun()

    with colC:
        if st.button("Clear"):
            st.session_state.book_sequence = []
            st.rerun()

    if st.session_state.book_sequence:
        st.info(" → ".join([id_to_title.get(b,b)
                            for b in st.session_state.book_sequence]))
    else:
        st.warning("No requests yet.")

    # ----------------ENGINE (C++fallback) ----------------
    def python_lru(cap, seq):
        from collections import deque
        dq = deque()
        pos = set()
        steps = []
        hit=miss=0
        for i,req in enumerate(seq,1):
            s={"step":i,"request":req,"removed":None,"status":"","shelf":[]}

            if req in pos:
                hit+=1; s["status"]="HIT"
                dq.remove(req); dq.append(req)
            else:
                miss+=1; s["status"]="MISS"
                if len(dq)<cap:
                    dq.append(req); pos.add(req)
                else:
                    ev=dq.popleft(); pos.remove(ev)
                    s["removed"]=ev
                    dq.append(req); pos.add(req)

            s["shelf"]=list(dq)
            steps.append(s)

        return {
            "capacity":cap,
            "steps":steps,
            "hits":hit,
            "misses":miss,
            "final_shelf":list(dq),
            "total_requests":len(seq)
        }

    req_ids = st.session_state.book_sequence[:]

    if st.button("▶️ Run Simulation", disabled=len(req_ids)==0):
        with st.spinner("Simulating..."):
            sim = python_lru(capacity, req_ids)

        st.success("Simulation completed!")

        # ---------------- 3-COLUMN LAYOUT ----------------
        mid, right = st.columns([3.5,1.7])

        # ===== CENTER PANEL — Maple Shelf =====
        with mid:
            st.subheader("Bookshelf")

            # Shelf visual bar
            st.markdown("""
            <div style="
                height: 32px;
                background: linear-gradient(180deg, #f4e2cc 0%, #e6c79a 45%, #d9b27a 100%);
                border-radius: 18px;
                box-shadow: 0 5px 18px rgba(0,0,0,0.22);
                margin-bottom: 40px;
            "></div>
            """, unsafe_allow_html=True)

            shelf_list = sim["final_shelf"]

            if shelf_list:
                shelf_html = """
                <div style="
                    display: flex;
                    justify-content: center;
                    gap: 40px;
                    padding: 20px;
                ">
                """

                for bid in shelf_list:
                    title = id_to_title.get(bid, bid)
                    author = books_df.loc[books_df[id_col] == bid, "author"].values
                    author = author[0] if len(author) else ""

                    h = abs(hash(bid)) % 360
                    bg = (
                        f"background:linear-gradient(135deg,"
                        f"hsl({h}, 75%, 75%),"
                        f"hsl({(h+35)%360}, 70%, 65%));"
                    )

                    shelf_html += f"""
<div style="
                        width: 160px;
                        height: 240px;
                        border-radius: 18px;
                        box-shadow: 0 12px 28px rgba(0,0,0,0.35);
                        padding: 18px;
                        display: flex;
                        flex-direction: column;
                        justify-content: center;
                        align-items: center;
                        {bg}
                        transition: transform 0.2s ease, box-shadow 0.2s ease;
                    "
                    onmouseover="this.style.transform='scale(1.06)'; this.style.boxShadow='0 16px 36px rgba(0,0,0,0.45)';"
                    onmouseout="this.style.transform='scale(1.0)'; this.style.boxShadow='0 12px 28px rgba(0,0,0,0.35)';"
                    >
                        <div style="font-weight:700; font-size:15px; text-align:center;">
                            {title}
                        </div>
                        <div style="font-size:12px; margin-top:6px; opacity:0.85;">
                            {author}
                        </div>
                        <div style="font-weight:700; margin-top:8px; font-size:14px;">
                            {bid}
                        </div>
</div>
"""

                shelf_html += "</div>"
                st.markdown(shelf_html, unsafe_allow_html=True)

            else:
                st.info("Shelf empty.")




            st.markdown("</div>", unsafe_allow_html=True)

            # ===== TIMELINE =====
            st.subheader("🔁 Timeline — Step Trace")
            steps = sim["steps"]

            timeline_html = "<div style='display:flex; gap:18px; overflow-x:auto; padding:10px 0;'>"
            for s in steps:
                sid = s["step"]
                rid = s["request"]
                title = id_to_title.get(rid,rid)
                h = abs(hash(rid)) % 360
                grad = f"background:linear-gradient(135deg, hsl({h}, 70%, 80%), hsl({(h+25)%360}, 70%, 65%));"
                icon = "✅" if s["status"]=="HIT" else "❌"

                timeline_html += f"""
<div style='min-width:140px; text-align:center;'>
    <div class='timeline-thumb' style="{grad}; display:flex; flex-direction:column; justify-content:center; align-items:center; padding:6px; border-radius:8px;'>
        <div style='font-size:11px; font-weight:600; text-align:center; line-height:1.1; color:#111;'>
            {title[:22]}
        </div>
    </div>
    <div style='font-size:12px; margin-top:6px;'>Step {sid}</div>
    <div style='font-size:16px; margin-top:4px;'>{icon}</div>

</div>
"""


            timeline_html += "</div>"
            st.markdown(timeline_html, unsafe_allow_html=True)

            # Expanders
            for s in steps:
                title = id_to_title.get(s["request"], s["request"])
                with st.expander(f"Step {s['step']}: {title} — {s['status']}"):
                    st.write("Shelf:", s["shelf"])
                    if s["removed"]:
                        st.write("Evicted:", id_to_title.get(s["removed"], s["removed"]))

        # ===== RIGHT PANEL — Stats =====
        with right:
            st.subheader("📊 Statistics")
            st.markdown("<div class='stat-card'>", unsafe_allow_html=True)

            st.metric("Shelf Capacity", sim["capacity"])
            st.metric("Total Requests", sim["total_requests"])
            st.metric("Hits", sim["hits"])
            st.metric("Misses", sim["misses"])

            # small pie chart
            fig, ax = plt.subplots(figsize=(2,2))
            ax.pie([sim["hits"], sim["misses"]],
                   labels=["Hit","Miss"],
                   autopct="%1.0f%%",
                   startangle=90)
            ax.axis("equal")
            st.pyplot(fig)

            st.markdown("</div>", unsafe_allow_html=True)

# END OF SIMULATION 




