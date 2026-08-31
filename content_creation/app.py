import os
import sys

# Ensure root folder is in sys.path to resolve imports properly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from content_creation.content_crew import content_crew
from content_creation.save_content import save_content
from tasks.revision_task import create_revision_task
from crewai import Crew, Process
from agents.editor_agent import editor_agent

st.set_page_config(page_title="CrewAI Content Creator", page_icon="📝", layout="wide")

st.title("📝 CrewAI Content Generator")

# Initialize Session State
if "status" not in st.session_state:
    st.session_state.status = "input"
if "current_content" not in st.session_state:
    st.session_state.current_content = None
if "inputs" not in st.session_state:
    st.session_state.inputs = {}

# Step 1: Input Form
if st.session_state.status == "input":
    with st.form("content_inputs"):
        st.subheader("Define Your Content")
        topic = st.text_input("Topic", "AI agents in software development")
        target_audience = st.text_input("Target Audience", "beginner and intermediate software developers")
        content_type = st.text_input("Content Type", "blog article")
        tone = st.text_input("Tone", "professional and beginner-friendly")
        word_count = st.number_input("Word Count", value=1500, min_value=100)
        primary_keyword = st.text_input("Primary Keyword", "AI agents")
        
        submitted = st.form_submit_button("Generate Content ✨")
        
        if submitted:
            st.session_state.inputs = {
                "topic": topic,
                "target_audience": target_audience,
                "content_type": content_type,
                "tone": tone,
                "word_count": word_count,
                "primary_keyword": primary_keyword
            }
            st.session_state.status = "generating"
            st.rerun()

# Step 2: Generation
elif st.session_state.status == "generating":
    st.info("🚀 Your AI Crew is researching, writing, editing, and optimizing the content. This may take a few minutes...")
    with st.spinner("Crew at work..."):
        try:
            result = content_crew.kickoff(inputs=st.session_state.inputs)
            st.session_state.current_content = str(result)
            st.session_state.status = "reviewing"
            st.rerun()
        except Exception as e:
            st.error(f"Error during generation: {e}")
            if st.button("Go Back"):
                st.session_state.status = "input"
                st.rerun()

# Step 3: Review
elif st.session_state.status == "reviewing":
    st.subheader("Review Generated Content")
    
    with st.container(height=600):
        st.markdown(st.session_state.current_content)
    
    st.divider()
    st.subheader("Decision")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Approve Content", use_container_width=True, type="primary"):
            st.session_state.status = "approved"
            st.rerun()
    with col2:
        if st.button("❌ Reject Content", use_container_width=True):
            st.session_state.status = "rejected"
            st.rerun()
            
    st.subheader("Request Changes")
    feedback = st.text_area("Provide feedback for the editor agent to revise the content:")
    if st.button("🔄 Submit Revision Request", use_container_width=True):
        if feedback.strip():
            st.session_state.feedback = feedback
            st.session_state.status = "revising"
            st.rerun()
        else:
            st.warning("Please enter some feedback first.")

# Step 4: Revising
elif st.session_state.status == "revising":
    st.info("🔄 Re-evaluating content based on your feedback...")
    with st.spinner("The Editor Agent is revising the content..."):
        try:
            revision_task = create_revision_task(
                final_content=st.session_state.current_content,
                human_feedback=st.session_state.feedback
            )
            
            revision_crew = Crew(
                agents=[editor_agent],
                tasks=[revision_task],
                process=Process.sequential,
                verbose=True
            )
            
            revised_result = revision_crew.kickoff(inputs=st.session_state.inputs)
            st.session_state.current_content = str(revised_result)
            st.session_state.status = "reviewing"
            st.rerun()
        except Exception as e:
            st.error(f"Error during revision: {e}")
            if st.button("Go Back"):
                st.session_state.status = "reviewing"
                st.rerun()

# Step 5: Approved / Rejected Outcomes
elif st.session_state.status == "approved":
    st.success("🎉 Content Approved!")
    file_path = save_content(st.session_state.current_content)
    st.info(f"Final content saved to: `{file_path}`")
    
    # --- HTML Download logic ---
    import markdown
    # Convert markdown to html with some basic styling
    html_content = markdown.markdown(st.session_state.current_content, extensions=['extra'])
    styled_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Generated Content</title>
<style>
    body {{ font-family: system-ui, -apple-system, sans-serif; line-height: 1.6; padding: 2rem; max-width: 800px; margin: 0 auto; color: #333; }}
    h1, h2, h3 {{ color: #111; }}
    pre {{ background: #f4f4f4; padding: 1rem; overflow-x: auto; border-radius: 5px; }}
    code {{ background: #f4f4f4; padding: 0.2rem 0.4rem; border-radius: 3px; font-family: monospace; }}
    blockquote {{ border-left: 4px solid #ccc; margin: 0; padding-left: 1rem; color: #666; }}
</style>
</head>
<body>
{html_content}
</body>
</html>"""
    
    st.download_button(
        label="📄 Download as HTML",
        data=styled_html,
        file_name="final_article.html",
        mime="text/html"
    )
    # ---------------------------

    st.markdown(st.session_state.current_content)
    
    if st.button("Start New Content"):
        st.session_state.clear()
        st.rerun()

elif st.session_state.status == "rejected":
    st.error("🚫 Content Rejected.")
    if st.button("Start Over"):
        st.session_state.clear()
        st.rerun()
