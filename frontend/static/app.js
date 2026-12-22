
const questionInput = document.getElementById("questionInput");
const sendButton = document.getElementById("sendButton");
const messagesContainer = document.getElementById("messagesContainer");
const welcomeScreen = document.getElementById("welcomeScreen");
const newChatButton = document.getElementById("newChatButton");

let isLoading = false;

function scrollToBottom() {
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    window.scrollTo({
        top: document.body.scrollHeight,
        behavior: "smooth"
    });
}

function addMessage(role, content) {
    const message = document.createElement("div");
    message.className = `message ${role === "user" ? "user-message" : "ai-message"}`;

    const avatar = document.createElement("div");
    avatar.className = "message-avatar";
    avatar.innerHTML = role === "user"
        ? '<i class="bi bi-person"></i>'
        : '<i class="bi bi-stars"></i>';

    const messageContent = document.createElement("div");
    messageContent.className = "message-content";

    const name = document.createElement("div");
    name.className = "message-name";
    name.textContent = role === "user" ? "YOU" : "OPERATIVE AI";

    const bubble = document.createElement("div");
    bubble.className = "message-bubble";
    bubble.textContent = content;

    messageContent.appendChild(name);
    messageContent.appendChild(bubble);

    message.appendChild(avatar);
    message.appendChild(messageContent);

    messagesContainer.appendChild(message);

    scrollToBottom();

    return message;
}

function addLoadingMessage() {
    const message = addMessage("assistant", "Analyzing your question...");
    message.querySelector(".message-bubble").classList.add("typing-indicator");
    return message;
}

function addDetails(message, data) {
    const details = document.createElement("div");
    details.className = "message-details";

    const queryType = (data.query_type || "UNKNOWN").toLowerCase();

    const badge = document.createElement("span");
    badge.className = `route-badge ${queryType}`;
    badge.textContent = `ROUTE: ${data.query_type || "UNKNOWN"}`;

    details.appendChild(badge);

    if (data.sql_query) {
        const sqlCard = document.createElement("details");
        sqlCard.className = "detail-card";

        const summary = document.createElement("summary");
        summary.textContent = "View generated SQL";

        const pre = document.createElement("pre");
        pre.textContent = data.sql_query;

        sqlCard.appendChild(summary);
        sqlCard.appendChild(pre);
        details.appendChild(sqlCard);
    }

    if (data.sql_result && data.sql_result.length > 0) {
        const resultCard = document.createElement("details");
        resultCard.className = "detail-card";

        const summary = document.createElement("summary");
        summary.textContent = `SQL results (${data.sql_result.length})`;

        const pre = document.createElement("pre");
        pre.textContent = JSON.stringify(data.sql_result, null, 2);

        resultCard.appendChild(summary);
        resultCard.appendChild(pre);
        details.appendChild(resultCard);
    }

    if (data.sources && data.sources.length > 0) {
        const sourceCard = document.createElement("details");
        sourceCard.className = "detail-card";

        const summary = document.createElement("summary");
        summary.textContent = `Sources (${data.sources.length})`;

        const sourceList = document.createElement("div");

        data.sources.forEach(source => {
            const item = document.createElement("div");
            item.className = "source-item";
            item.textContent =
                `${source.document} · Chunk ${source.chunk_id}`;
            sourceList.appendChild(item);
        });

        sourceCard.appendChild(summary);
        sourceCard.appendChild(sourceList);
        details.appendChild(sourceCard);
    }

    message.querySelector(".message-content").appendChild(details);
    scrollToBottom();
}

async function sendQuestion(question) {
    if (isLoading || !question.trim()) {
        return;
    }

    isLoading = true;
    sendButton.disabled = true;

    welcomeScreen.style.display = "none";

    addMessage("user", question);

    const loadingMessage = addLoadingMessage();

    questionInput.value = "";
    questionInput.style.height = "auto";

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong.");
        }

        loadingMessage.remove();

        const aiMessage = addMessage(
            "assistant",
            data.answer || "No answer was generated."
        );

        addDetails(aiMessage, data);

    } catch (error) {
        loadingMessage.remove();

        addMessage(
            "assistant",
            `Error: ${error.message}`
        );

    } finally {
        isLoading = false;
        sendButton.disabled = false;
        questionInput.focus();
    }
}

sendButton.addEventListener("click", () => {
    sendQuestion(questionInput.value);
});

questionInput.addEventListener("keydown", event => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendQuestion(questionInput.value);
    }
});

questionInput.addEventListener("input", () => {
    questionInput.style.height = "auto";
    questionInput.style.height =
        Math.min(questionInput.scrollHeight, 120) + "px";
});

document.querySelectorAll(".suggestion-card").forEach(button => {
    button.addEventListener("click", () => {
        const question = button.dataset.question;
        sendQuestion(question);
    });
});

newChatButton.addEventListener("click", () => {
    messagesContainer.innerHTML = "";
    welcomeScreen.style.display = "block";
    questionInput.value = "";
    questionInput.focus();
});

document.getElementById("historyButton").addEventListener("click", () => {
    alert("Chat history will be available in a future version.");
});
