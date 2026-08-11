#Load Pacakages
from dotenv import load_dotenv
import sqlite3
import uuid
from datetime import datetime

import gradio as gr

from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langgraph.checkpoint.sqlite import SqliteSaver



load_dotenv()

#Define Basics tools

def get_date():
    """Get today's date."""

    print("get_date tool was called")

    return datetime.now().strftime("%Y-%m-%d")

#Add a search tool with limit
search_tool = TavilySearch(
    max_results=5
)


#Add a DB and connect

conn = sqlite3.connect(
    "chatbot.db",
    check_same_thread=False
)

checkpoint = SqliteSaver(conn)


#Add LLM's
MODELS = {
    "Gemma 4 12B": "gemma4:12b",
    "Llama 3.2": "llama3.2",
    "Qwen 3": "qwen3"
}

#Define the agent function

SYSTEM_PROMPT = """
You are a helpful AI assistant.

Answer users' questions clearly and accurately.

TOOLS:

1. get_date
Use this tool ONLY when the user explicitly asks:
- What is today's date?
- What date is it today?
- What is the current date?

2. search_tool
Use this tool when the user asks for information that is:
- current
- recent
- time-sensitive
- news-related
- dependent on the internet
- likely to have changed recently

Do not use the search tool unnecessarily.

When using search, summarize the results clearly.
"""



def create_my_agent(model_name):

    llm = ChatOllama(
        model=model_name
    )

    return create_agent(
        model=llm,
        tools=[
            get_date,
            search_tool
        ],
        system_prompt=SYSTEM_PROMPT,
        checkpointer=checkpoint
    )


#Set default LLM

agent = create_my_agent(
    MODELS["Gemma 4 12B"]
)


#Create a chat function with unit ID for each user

def chat(message, history, thread_id, model_choice):

    global agent

    model_name = MODELS.get(
        model_choice,
        "gemma4:12b"
    )

    print("--------------------------------")
    print("Thread:", thread_id)
    print("Model:", model_name)
    print("User:", message)

    # Create agent using selected model
    agent = create_my_agent(model_name)

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ]
        },
        config=config
    )

    last_response = response["messages"][-1].content

    print("Assistant:", last_response)

    return last_response




def new_chat():

    new_thread_id = str(uuid.uuid4())

    return (
        new_thread_id,
        [],
        "💬 **New conversation**"
    )


#Add css output
css = """


.gradio-container {

    max-width: 1500px !important;

    min-height: 100vh !important;

    padding: 0 !important;

    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(99,102,241,0.18),
            transparent 30%
        ),
        radial-gradient(
            circle at 90% 20%,
            rgba(236,72,153,0.16),
            transparent 30%
        ),
        radial-gradient(
            circle at 50% 100%,
            rgba(14,165,233,0.12),
            transparent 35%
        ),
        #08080d !important;

    color: #f8fafc !important;
}


.gradio-container::before {

    content: "";

    position: fixed;

    width: 600px;
    height: 600px;

    top: -250px;
    left: -200px;

    background:
        linear-gradient(
            135deg,
            #6366f1,
            #8b5cf6,
            #ec4899,
            #06b6d4
        );

    filter: blur(120px);

    opacity: 0.12;

    animation:
        floatingGradient 15s
        ease-in-out
        infinite alternate;

    pointer-events: none;

    z-index: 0;
}


@keyframes floatingGradient {

    0% {
        transform:
            translate(0px, 0px)
            scale(1);
    }

    50% {
        transform:
            translate(300px, 150px)
            scale(1.2);
    }

    100% {
        transform:
            translate(600px, 50px)
            scale(0.9);
    }
}


.app {

    position: relative;

    z-index: 1;

    min-height: 100vh;
}


.header {

    height: 72px;

    display: flex;

    align-items: center;

    justify-content: space-between;

    padding: 0 25px;

    background:
        rgba(8,8,13,0.75);

    backdrop-filter:
        blur(20px);

    border-bottom:
        1px solid
        rgba(255,255,255,0.08);
}


.logo {

    display: flex;

    align-items: center;

    gap: 12px;

    font-size: 20px;

    font-weight: 800;
}


.logo-icon {

    width: 40px;
    height: 40px;

    display: flex;

    align-items: center;

    justify-content: center;

    border-radius: 12px;

    background:
        linear-gradient(
            135deg,
            #6366f1,
            #8b5cf6,
            #ec4899
        );

    box-shadow:
        0 8px 30px
        rgba(99,102,241,0.35);
}


.logo-text {

    background:
        linear-gradient(
            90deg,
            #ffffff,
            #c4b5fd,
            #f9a8d4
        );

    -webkit-background-clip: text;

    -webkit-text-fill-color: transparent;
}


.sidebar {

    min-height:
        calc(100vh - 72px);

    padding: 20px 15px;

    background:
        rgba(10,10,17,0.72);

    border-right:
        1px solid
        rgba(255,255,255,0.07);

    backdrop-filter:
        blur(25px);
}


.new-chat {

    width: 100% !important;

    border-radius: 14px !important;

    background:
        linear-gradient(
            135deg,
            #6366f1,
            #8b5cf6
        ) !important;

    border: none !important;

    color: white !important;

    font-weight: 700 !important;

    box-shadow:
        0 8px 25px
        rgba(99,102,241,0.25);
}


.new-chat:hover {

    transform:
        translateY(-2px);

    box-shadow:
        0 12px 35px
        rgba(99,102,241,0.35);
}


.sidebar-heading {

    margin-top: 28px;

    margin-bottom: 10px;

    color: #64748b;

    font-size: 11px;

    font-weight: 700;

    text-transform: uppercase;

    letter-spacing: 1.2px;
}



.model-selector {

    border-radius: 12px !important;
}




.main-area {

    min-height:
        calc(100vh - 72px);

    padding:
        25px 40px;
}


.welcome {

    text-align: center;

    margin:
        45px auto 20px;

    max-width: 800px;
}


.welcome-title {

    font-size: 42px;

    font-weight: 800;

    line-height: 1.1;

    background:
        linear-gradient(
            90deg,
            #ffffff,
            #a78bfa,
            #f472b6
        );

    -webkit-background-clip: text;

    -webkit-text-fill-color: transparent;
}


.welcome-subtitle {

    margin-top: 14px;

    color: #94a3b8;

    font-size: 16px;
}


.chatbot {

    max-width: 950px !important;

    margin:
        0 auto !important;

    border: none !important;

    background:
        transparent !important;
}


/* User */

.message.user {

    background:
        linear-gradient(
            135deg,
            #6366f1,
            #7c3aed
        ) !important;

    color: white !important;

    border-radius:
        20px 20px 5px 20px !important;

    padding:
        13px 17px !important;

    box-shadow:
        0 8px 25px
        rgba(99,102,241,0.18);
}



.message.bot {

    background:
        rgba(30,41,59,0.72) !important;

    color: #f1f5f9 !important;

    border:
        1px solid
        rgba(255,255,255,0.07) !important;

    border-radius:
        20px 20px 20px 5px !important;

    padding:
        14px 18px !important;

    backdrop-filter:
        blur(15px);
}



textarea {

    background:
        rgba(15,23,42,0.85) !important;

    border:
        1px solid
        rgba(139,92,246,0.25) !important;

    border-radius:
        18px !important;

    color:
        white !important;

    padding:
        15px !important;
}


textarea:focus {

    border-color:
        rgba(139,92,246,0.75) !important;

    box-shadow:
        0 0 0 3px
        rgba(139,92,246,0.12) !important;
}


button {

    border-radius:
        12px !important;

    transition:
        all .2s ease !important;
}


button:hover {

    transform:
        translateY(-1px);
}




.theme-button {

    margin-top: 10px;
}


.footer {

    text-align: center;

    color: #475569;

    font-size: 11px;

    margin-top: 12px;
}



.light-mode {

    background:
        linear-gradient(
            135deg,
            #f8fafc,
            #eef2ff
        ) !important;

    color: #0f172a !important;
}

"""


#Gradio App

with gr.Blocks(
    title="AI Workspace"
) as block:


    thread_id = gr.State(
        value=lambda: str(uuid.uuid4())
    )

    dark_mode = gr.State(
        True
    )


#Html

    gr.HTML(
        """
        <div class="header">

            <div class="logo">

                <div class="logo-icon">
                    ✦
                </div>

                <div class="logo-text">
                    AI Workspace
                </div>

            </div>

        </div>
        """
    )



    with gr.Row():



        with gr.Column(
            scale=1,
            min_width=230,
            elem_classes="sidebar"
        ):

            new_chat_button = gr.Button(
                "＋  New Chat",
                elem_classes="new-chat"
            )


            gr.HTML(
                """
                <div class="sidebar-heading">
                    Conversations
                </div>
                """
            )


            conversation_history = gr.Markdown(
                """
                💬 **Current conversation**

                Start chatting to create a conversation.
                """
            )


            gr.HTML(
                """
                <div class="sidebar-heading">
                    Model
                </div>
                """
            )


            model_selector = gr.Dropdown(
                choices=list(MODELS.keys()),

                value="Gemma 4 12B",

                label="",

                info="Select your Ollama model",

                elem_classes="model-selector"
            )


            gr.HTML(
                """
                <div class="sidebar-heading">
                    Appearance
                </div>
                """
            )


            theme_button = gr.Button(
                "🌙 Dark Mode",
                elem_classes="theme-button"
            )


        with gr.Column(
            scale=4,
            elem_classes="main-area"
        ):

            gr.HTML(
                """
                <div class="welcome">

                    <div class="welcome-title">
                        What can I help you with?
                    </div>

                    <div class="welcome-subtitle">
                        Search the web, ask questions,
                        explore ideas and get things done.
                    </div>

                </div>
                """
            )


            chatbot = gr.Chatbot(
                height=560,

                show_label=False,

                elem_classes="chatbot"
            )

            gr.ChatInterface(
                fn=chat,

                chatbot=chatbot,

                additional_inputs=[
                    thread_id,
                    model_selector
                ],

                textbox=gr.Textbox(
                    placeholder=
                    "Message your AI assistant...",
                    container=False
                ),

                submit_btn="➤ Send",

                stop_btn="■ Stop",

            )


            gr.HTML(
                """
                <div class="footer">
                    Local AI • Ollama • LangChain • LangGraph • Tavily
                </div>
                """
            )


    def create_new_chat():

        new_id = str(uuid.uuid4())

        return (
            new_id,
            [],
            "💬 **New conversation**"
        )


    new_chat_button.click(
        fn=create_new_chat,

        outputs=[
            thread_id,
            chatbot,
            conversation_history
        ]
    )


block.launch(
    css=css,
    theme=gr.themes.Soft(
        primary_hue="indigo",
        secondary_hue="pink",
        neutral_hue="slate"
    )
)


