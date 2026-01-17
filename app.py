import streamlit as st
import feedparser
import datetime

# ページ設定
st.set_page_config(
    page_title="AI News Dashboard",
    page_icon="🤖",
    layout="wide"
)

# CSSによるカードデザインの適用
st.markdown("""
<style>
    .news-card {
        padding: 20px;
        border-radius: 10px;
        background-color: #262730;
        margin-bottom: 20px;
        border: 1px solid #464b5d;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s;
    }
    .news-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);
    }
    .news-title {
        font-size: 1.2em;
        font-weight: bold;
        margin-bottom: 10px;
        color: #ffffff;
    }
    .news-date {
        font-size: 0.8em;
        color: #b2b2b2;
        margin-bottom: 10px;
    }
    .news-summary {
        font-size: 0.95em;
        color: #e0e0e0;
        margin-bottom: 15px;
        line-height: 1.5;
    }
    /* Streamlitのデフォルトリンクスタイルを上書きする場合 */
    a {
        text-decoration: none;
    }
    
    /* モバイル対応（画面幅が狭い場合） */
    @media (max-width: 768px) {
        .news-card {
            padding: 15px;
            margin-bottom: 15px;
        }
        .news-title {
            font-size: 1.1em;
        }
        .news-summary {
            font-size: 0.9em;
            display: -webkit-box;
            -webkit-line-clamp: 3; /* 3行で省略 */
            -webkit-box-orient: vertical;
            overflow: hidden;
        }
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.title("🤖 AIニュース収集ダッシュボード")

    # サイドバー：検索機能
    st.sidebar.header("検索設定")
    search_query = st.sidebar.text_input(
        "検索ワード",
        value="Artificial Intelligence"
    )

    # 検索ワードに応じてURLを生成（日本語ニュースを優先）
    import urllib.parse
    encoded_query = urllib.parse.quote(search_query)
    # Google News RSS URL format
    rss_url = f"https://news.google.com/rss/search?q={encoded_query}&hl=ja&gl=JP&ceid=JP:ja"

    if search_query:
        st.subheader(f"「{search_query}」の最新ニュース")
        
        # データの取得
        feed = feedparser.parse(rss_url)
        
        if feed.entries:
            # 最新記事を表示
            for entry in feed.entries:
                with st.container():
                    # 公開日の整形（可能な場合）
                    published = entry.get("published", "日付不明")
                    try:
                        # 日付のパースを試みる（必要に応じて）
                        # Google Newsの日付形式例: "Fri, 17 Jan 2025 03:00:00 GMT"
                        pass 
                    except:
                        pass

                    # HTMLなしのサマリーを取得（簡易的）
                    summary = entry.get("summary", "要約なし")
                    # HTMLタグが含まれる場合があるので、BeautifulSoupなどで除去するか、そのまま表示するか
                    # ここではStreamlitがHTMLをある程度解釈しないため、そのまま表示しつつ、
                    # デザインのためにHTMLコンポーネントを使うことも検討
                    # ただし要件の「カード型」を再現するためHTMLを使用
                    
                    # リンクボタンのためのURL
                    link = entry.get("link", "#")

                    # カード表示
                    # st.markdownを使ってカスタマイズされたHTMLを描画するか、
                    # Streamlitネイティブのコンポーネントを組み合わせる。
                    # ここではネイティブコンポーネントで見やすく整形する。
                    
                    with st.container(): # カードコンテナ
                        col1, col2 = st.columns([1, 0.01]) # 余白調整用
                        with col1:
                            st.markdown(f"""
                            <div class="news-card">
                                <div class="news-title">{entry.title}</div>
                                <div class="news-date">📅 {published}</div>
                                <div class="news-summary">{summary}</div>
                            </div>
                            """, unsafe_allow_html=True)
                            st.link_button("元記事を読む", link)
                
                st.write("") # スペース
        else:
            st.warning("ニュースが見つかりませんでした。検索ワードを変更してみてください。")
    else:
        st.info("サイドバーから検索ワードを入力してください。")

if __name__ == "__main__":
    main()
