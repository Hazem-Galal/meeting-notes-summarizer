"""
Meeting Notes Summarizer - Streamlit App with Environment Variables
A beautiful, responsive web app for summarizing meeting notes using AWS Bedrock
"""

import streamlit as st
import requests
import json
from datetime import datetime
from config import API_ENDPOINT, APP_NAME, APP_VERSION

# Page configuration
st.set_page_config(
    page_title=APP_NAME,
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling with light theme
st.markdown("""
    <style>
    /* Light theme background */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .main {
        padding: 2rem;
        background: transparent;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
    }
    
    /* Button styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Summary card */
    .summary-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* Action items */
    .action-item {
        background: linear-gradient(135deg, #e0f2fe 0%, #dbeafe 100%);
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #10b981;
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.08);
    }
    .action-owner {
        color: #0369a1;
        font-weight: 600;
    }
    .action-deadline {
        background: #f59e0b;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 12px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    .action-task {
        color: #1e293b;
        margin-top: 0.5rem;
    }
    
    /* Headers */
    h1 {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Input fields */
    .stTextInput>div>div>input,
    .stTextArea>div>div>textarea {
        background: white;
        border: 2px solid #e2e8f0;
        border-radius: 8px;
    }
    
    /* Info boxes */
    .stAlert {
        background: white;
        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# Sample transcript
SAMPLE_TRANSCRIPT = """Today we discussed the migration to AWS Bedrock for our AI workloads. The team raised concerns about API Gateway latency issues we've been experiencing. 

Sarah proposed implementing Redis caching to improve performance. After discussion, we decided to proceed with a Redis proof of concept next sprint. 

Action items:
- DevOps will configure the test environment by next week
- Backend team needs to measure current API Gateway latency under load this week
- We need to confirm which Bedrock model to use for the summarization prototype

There's some uncertainty around our current API performance baseline which could be a blocker. We'll follow up on the caching results and Bedrock model selection in next week's meeting."""

# Initialize session state
if 'summary' not in st.session_state:
    st.session_state.summary = None
if 'transcript' not in st.session_state:
    st.session_state.transcript = ""
if 's3_storage' not in st.session_state:
    st.session_state.s3_storage = None

# Header
st.title(f"📝 {APP_NAME}")
st.markdown("### Transform your meeting transcripts into structured summaries with AI")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("ℹ️ About")
    st.info(f"""
    **{APP_NAME}** v{APP_VERSION}
    
    Uses AWS Bedrock (Claude 3 Haiku) to automatically generate structured meeting summaries.
    
    **Features:**
    - Executive summary
    - Key discussion points
    - Decisions made
    - Action items with owners
    - Risks and blockers
    - Follow-up topics
    """)
    
    st.header("📊 Statistics")
    if st.session_state.transcript:
        char_count = len(st.session_state.transcript)
        word_count = len(st.session_state.transcript.split())
        st.metric("Characters", f"{char_count:,}")
        st.metric("Words", f"{word_count:,}")
        st.metric("Max Allowed", "100,000")
    
    st.header("🔧 Settings")
    show_json = st.checkbox("Show JSON Response", value=False)
    auto_scroll = st.checkbox("Auto-scroll to Results", value=True)
    save_to_s3 = st.checkbox("Save to S3", value=False, help="Save transcript and summary to S3 bucket")
    
    st.markdown("---")
    st.markdown(f"**API Endpoint:**")
    st.code(API_ENDPOINT, language="text")
    st.markdown("**Powered by AWS Bedrock**")
    st.markdown("Built with Streamlit 🎈")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📄 Input")
    
    # Meeting title
    meeting_title = st.text_input(
        "Meeting Title (Optional)",
        placeholder="e.g., Weekly Engineering Sync",
        help="Give your meeting a descriptive title"
    )
    
    # Transcript input
    transcript = st.text_area(
        "Meeting Transcript *",
        value=st.session_state.transcript,
        height=300,
        placeholder="Paste your meeting notes or transcript here...\n\nExample:\nToday we discussed the new feature launch. Sarah will lead the design sprint starting next Monday...",
        help="Enter the full meeting transcript or notes"
    )
    st.session_state.transcript = transcript
    
    # Character count
    if transcript:
        char_count = len(transcript)
        color = "🟢" if char_count < 80000 else "🟡" if char_count < 100000 else "🔴"
        st.caption(f"{color} {char_count:,} / 100,000 characters")

with col2:
    st.subheader("🎯 Quick Actions")
    
    # Load sample button
    if st.button("📋 Load Sample Transcript", use_container_width=True):
        st.session_state.transcript = SAMPLE_TRANSCRIPT
        st.rerun()
    
    # Clear button
    if st.button("🗑️ Clear All", use_container_width=True):
        st.session_state.transcript = ""
        st.session_state.summary = None
        st.session_state.s3_storage = None
        st.rerun()
    
    st.markdown("---")
    
    # Generate summary button
    if st.button("✨ Generate Summary", type="primary", use_container_width=True):
        if not transcript or len(transcript.strip()) < 10:
            st.error("⚠️ Please enter a meeting transcript (at least 10 characters)")
        elif len(transcript) > 100000:
            st.error("⚠️ Transcript too long. Maximum 100,000 characters allowed.")
        else:
            with st.spinner("🤖 Generating summary with AWS Bedrock..."):
                try:
                    # Prepare request
                    request_body = {"transcript": transcript}
                    if meeting_title:
                        request_body["meeting_title"] = meeting_title
                    if save_to_s3:
                        request_body["save_to_s3"] = True
                    
                    # Call API
                    response = requests.post(
                        API_ENDPOINT,
                        json=request_body,
                        headers={"Content-Type": "application/json"},
                        timeout=60
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        if data.get("status") == "success":
                            st.session_state.summary = data.get("meeting_summary")
                            st.session_state.s3_storage = data.get("storage")
                            
                            success_msg = "✅ Summary generated successfully!"
                            if data.get("storage"):
                                success_msg += f"\n\n💾 Saved to S3:\n- Transcript: `{data['storage'].get('transcript_key')}`\n- Summary: `{data['storage'].get('summary_key')}`"
                            st.success(success_msg)
                            
                            if auto_scroll:
                                st.rerun()
                        else:
                            st.error(f"❌ Error: {data.get('message', 'Unknown error')}")
                    else:
                        error_data = response.json() if response.text else {}
                        st.error(f"❌ API Error ({response.status_code}): {error_data.get('message', 'Failed to generate summary')}")
                
                except requests.exceptions.Timeout:
                    st.error("⏱️ Request timed out. Please try again with a shorter transcript.")
                except requests.exceptions.RequestException as e:
                    st.error(f"🌐 Network error: {str(e)}")
                except Exception as e:
                    st.error(f"❌ Unexpected error: {str(e)}")

# Display results
if st.session_state.summary:
    st.markdown("---")
    st.header("📊 Meeting Summary")
    
    summary = st.session_state.summary
    
    # Meeting title
    st.markdown(f"## 📌 {summary.get('meeting_title', 'Untitled Meeting')}")
    
    # Executive summary
    with st.container():
        st.markdown("### 📋 Executive Summary")
        st.markdown(f"<div class='summary-card'>{summary.get('executive_summary', 'No summary available')}</div>", unsafe_allow_html=True)
    
    # Create columns for better layout
    col1, col2 = st.columns(2)
    
    with col1:
        # Key discussion points
        st.markdown("### 💬 Key Discussion Points")
        points = summary.get('key_discussion_points', [])
        if points:
            for point in points:
                st.markdown(f"- {point}")
        else:
            st.info("No discussion points identified")
        
        # Decisions made
        st.markdown("### ✅ Decisions Made")
        decisions = summary.get('decisions_made', [])
        if decisions:
            for decision in decisions:
                st.markdown(f"- {decision}")
        else:
            st.info("No decisions recorded")
    
    with col2:
        # Risks/Blockers
        risks = summary.get('risks_blockers', [])
        if risks:
            st.markdown("### ⚠️ Risks / Blockers")
            for risk in risks:
                st.warning(f"⚠️ {risk}")
        
        # Follow-up topics
        follow_ups = summary.get('follow_up_topics', [])
        if follow_ups:
            st.markdown("### 🔄 Follow-up Topics")
            for topic in follow_ups:
                st.markdown(f"- {topic}")
    
    # Action items (full width)
    st.markdown("### 🎯 Action Items")
    action_items = summary.get('action_items', [])
    if action_items:
        for item in action_items:
            owner = item.get('owner', 'Unassigned')
            task = item.get('task', 'No task description')
            deadline = item.get('deadline', 'No deadline')
            
            st.markdown(f"""
                <div class='action-item'>
                    <div style='display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.5rem;'>
                        <span class='action-owner'>👤 {owner}</span>
                        <span class='action-deadline'>📅 {deadline}</span>
                    </div>
                    <div class='action-task'>{task}</div>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No action items identified")
    
    # Export options
    st.markdown("---")
    st.subheader("💾 Export Options")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Export JSON
        json_str = json.dumps(summary, indent=2)
        st.download_button(
            label="📥 Download JSON",
            data=json_str,
            file_name=f"meeting-summary-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json",
            mime="application/json",
            use_container_width=True,
            type="primary"
        )
    
    with col2:
        # Export Text
        text_output = f"""MEETING SUMMARY
{'='*50}

Meeting Title: {summary.get('meeting_title', 'Untitled')}

Executive Summary:
{summary.get('executive_summary', '')}

Key Discussion Points:
"""
        for point in summary.get('key_discussion_points', []):
            text_output += f"  • {point}\n"
        
        text_output += "\nDecisions Made:\n"
        for decision in summary.get('decisions_made', []):
            text_output += f"  • {decision}\n"
        
        text_output += "\nAction Items:\n"
        for item in summary.get('action_items', []):
            text_output += f"  • {item.get('owner')}: {item.get('task')} (Due: {item.get('deadline')})\n"
        
        if summary.get('risks_blockers'):
            text_output += "\nRisks / Blockers:\n"
            for risk in summary.get('risks_blockers', []):
                text_output += f"  • {risk}\n"
        
        if summary.get('follow_up_topics'):
            text_output += "\nFollow-up Topics:\n"
            for topic in summary.get('follow_up_topics', []):
                text_output += f"  • {topic}\n"
        
        st.download_button(
            label="📄 Download Text",
            data=text_output,
            file_name=f"meeting-summary-{datetime.now().strftime('%Y%m%d-%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True,
            type="primary"
        )
    
    with col3:
        # Copy to clipboard (show JSON)
        if st.button("📋 Copy JSON", use_container_width=True, type="primary"):
            st.code(json_str, language="json")
    
    # Show S3 storage info if available
    if st.session_state.s3_storage:
        st.markdown("---")
        st.subheader("💾 S3 Storage")
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"**Transcript:**\n`{st.session_state.s3_storage.get('transcript_key')}`")
        with col2:
            st.info(f"**Summary:**\n`{st.session_state.s3_storage.get('summary_key')}`")
    
    # Show raw JSON if enabled
    if show_json:
        st.markdown("---")
        st.subheader("🔍 Raw JSON Response")
        st.json(summary)

# Footer
st.markdown("---")
st.markdown(f"""
    <div style='text-align: center; color: #64748b; padding: 2rem;'>
        <p>Built with ❤️ using AWS Bedrock (Claude 3 Haiku) and Streamlit</p>
        <p style='font-size: 0.9rem;'>Transform your meetings into actionable insights</p>
        <p style='font-size: 0.8rem;'>Version {APP_VERSION}</p>
    </div>
""", unsafe_allow_html=True)
