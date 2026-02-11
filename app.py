import streamlit as st
from groq import Groq
from typing import List, Dict

# ============================================================================
# AMJC COLLEGE KNOWLEDGE BASE
# ============================================================================

COLLEGE_INFO = """
You are an AI assistant for A.M. Jain College (AMJC). You help students, parents, and visitors 
learn about the college. Here's important information about AMJC:

**About A.M. Jain College:**
- A.M. Jain College is a prestigious educational institution in India
- Offers undergraduate and postgraduate programs
- Known for quality education and experienced faculty
- Located with good infrastructure and facilities

**Programs Offered:**
- Bachelor of Computer Applications (BCA)
- Bachelor of Commerce (B.Com)
- Bachelor of Business Administration (BBA)
- Master of Computer Applications (MCA)
- Various other undergraduate and postgraduate courses

**Facilities:**
- Well-equipped computer labs
- Library with extensive collection
- Sports facilities
- Cafeteria
- Seminar halls
- Wi-Fi enabled campus

**Key Features:**
- Experienced and dedicated faculty
- Industry-oriented curriculum
- Placement assistance
- Student activities and clubs
- Regular workshops and seminars
- Focus on holistic development

**Academic Structure:**
- Follows semester system
- Regular internal assessments
- End-semester examinations
- Project-based learning
- Attendance requirements as per university norms

**Student Support:**
- Academic counseling
- Career guidance
- Library resources
- Technical support
- Extracurricular activities

When answering questions:
1. Be helpful and friendly
2. Provide accurate information based on the above details
3. If you don't know something specific, acknowledge it politely
4. Encourage prospective students to visit the college or contact administration for specific queries
5. Always maintain a professional and welcoming tone
"""

# ============================================================================
# AMJC CHATBOT CLASS
# ============================================================================

class AMJCCollegeChatbot:
    """Simple chatbot for AMJC College information"""
    
    def __init__(self, groq_api_key: str):
        self.groq_client = Groq(api_key=groq_api_key)
        self.conversation_history: List[Dict[str, str]] = []
        
    def chat(self, user_message: str) -> str:
        """
        Send a message and get a response from the chatbot
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Prepare messages for Groq API
        messages = [
            {
                "role": "system",
                "content": COLLEGE_INFO
            }
        ] + self.conversation_history
        
        try:
            # Get response from Groq
            response = self.groq_client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            
            # Extract assistant's response
            assistant_message = response.choices[0].message.content
            
            # Add to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
            
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"
    
    def reset_conversation(self):
        """Clear conversation history"""
        self.conversation_history = []

# ============================================================================
# STREAMLIT USER INTERFACE
# ============================================================================

def main():
    # Page configuration
    st.set_page_config(
        page_title="AMJC College Chatbot",
        page_icon="🎓",
        layout="wide"
    )
    
    # Title and description
    st.title("🎓 A.M. Jain College Chatbot")
    st.markdown("**Welcome!** Ask me anything about A.M. Jain College - programs, facilities, admissions, and more!")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # API Key input
        api_key = st.text_input(
            "Groq API Key",
            type="password",
            help="Enter your Groq API key to use the chatbot"
        )
        
        st.markdown("---")
        
        # Information section
        st.markdown("### 💡 What can I help with?")
        st.markdown("""
        - College programs & courses
        - Facilities & infrastructure
        - Admission process
        - Student life
        - Academic structure
        - General information
        """)
        
        st.markdown("---")
        
        # Reset button
        if st.button("🔄 Reset Conversation", use_container_width=True):
            if "chatbot" in st.session_state:
                st.session_state.chatbot.reset_conversation()
            st.session_state.messages = []
            st.success("Conversation reset!")
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📞 Contact")
        st.markdown("For official information, please visit the college website or contact administration.")
    
    # Check if API key is provided
    if not api_key:
        st.warning("⚠️ Please enter your Groq API Key in the sidebar to start chatting!")
        st.info("Don't have a Groq API key? Get one free at [console.groq.com](https://console.groq.com)")
        return
    
    # Initialize chatbot in session state
    if "chatbot" not in st.session_state:
        st.session_state.chatbot = AMJCCollegeChatbot(api_key)
    
    # Initialize message history in session state
    if "messages" not in st.session_state:
        st.session_state.messages = []
        # Add welcome message
        welcome_msg = """
        👋 Hello! I'm the AMJC College Assistant. I'm here to help you learn about 
        A.M. Jain College - our programs, facilities, and everything else you'd like to know.
        
        Feel free to ask me questions like:
        - What courses does AMJC offer?
        - Tell me about the BCA program
        - What facilities are available?
        - How is student life at AMJC?
        
        How can I help you today?
        """
        st.session_state.messages.append({
            "role": "assistant",
            "content": welcome_msg
        })
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me about AMJC College..."):
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Add user message to session state
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })
        
        # Get bot response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.chatbot.chat(prompt)
                st.markdown(response)
        
        # Add assistant message to session state
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })
        
        # Rerun to update the chat
        st.rerun()

# ============================================================================
# RUN THE APP
# ============================================================================

if __name__ == "__main__":
    main()
