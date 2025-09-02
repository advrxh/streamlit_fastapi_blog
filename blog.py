import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

def get_blogs():
    return requests.get(f"{API_URL}/blogs").json()

def get_blog(blog_id):
    return requests.get(f"{API_URL}/blogs/{blog_id}").json()

if "page" not in st.session_state:
    st.session_state.page = "home"
if "blog_id" not in st.session_state:
    st.session_state.blog_id = None

if st.session_state.page == "home":
    st.title("📝 Blog App")
    blogs = get_blogs()

    st.header("All Blogs")
    for i, blog in enumerate(blogs):
        if st.button(f"{i+1}. {blog['title']}"):
            st.session_state.blog_id = blog["id"]
            st.session_state.page = "detail"
            st.rerun()

    st.subheader("Create Blog")
    title = st.text_input("Title")
    content = st.text_area("Content")
    if st.button("Create"):
        requests.post(f"{API_URL}/blogs", json={"title": title, "content": content})
        st.rerun()

elif st.session_state.page == "detail":
    blog = get_blog(st.session_state.blog_id)
    st.title(blog["title"])
    st.write(blog["content"])

    st.divider()

    st.write("""### Modify Blog""")

    new_title = st.text_input("Edit Title", blog["title"])
    new_content = st.text_area("Edit Content", blog["content"])

    if st.button("Update"):
        requests.put(f"{API_URL}/blogs/{blog['id']}", json={"id": blog["id"], "title": new_title, "content": new_content})
        st.rerun()

    if st.button("Delete"):
        requests.delete(f"{API_URL}/blogs/{blog['id']}")
        st.session_state.page = "home"
        st.rerun()

    if st.button("⬅ Back"):
        st.session_state.page = "home"
        st.rerun()

