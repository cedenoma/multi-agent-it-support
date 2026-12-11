
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");
const sendButton = document.getElementById("send-button");
const loading = document.getElementById("loading");

const activityLog = document.getElementById("activity-log");
const workflowStatus = document.getElementById("workflow-status");
const revisionCount = document.getElementById("revision-count");

const feedbackPanel = document.getElementById("feedback-panel");
const resolvedButton = document.getElementById("resolved-button");
const unresolvedButton = document.getElementById("unresolved-button");

let lastProblem = "";
let busy = false;

let conversationHistory = [];
const MAX_HISTORY = 10;

const agentCards = {
    "Diagnosis Agent": "diagnosis-agent",
    "Troubleshooting Agent": "troubleshooting-agent",
    "Review Agent": "review-agent",
    "Support Agent": "support-agent"
};




// Recognized technology support domains
const TRUSTED_DOMAINS = [
    "epson.com",
    "epson.eu",
    "microsoft.com",
    "hp.com",
    "dell.com",
    "lenovo.com",
    "brother.com",
    "brother-usa.com",
    "canon.com",
    "usa.canon.com",
    "apple.com",
    "intel.com",
    "amd.com",
    "nvidia.com",
    "asus.com",
    "acer.com",
    "samsung.com",
    "ubuntu.com",
    "mozilla.org",
    "google.com",
    "tp-link.com",
    "netgear.com",
    "cisco.com"
];


// Validate HTTPS links and trusted domains
function isSafeLink(url) {
    try {
        const parsed = new URL(url);
        const hostname = parsed.hostname.toLowerCase();

        const trustedDomain = TRUSTED_DOMAINS.some(
            domain =>
                hostname === domain ||
                hostname.endsWith("." + domain)
        );

        return (
            parsed.protocol === "https:" &&
            parsed.username === "" &&
            parsed.password === "" &&
            parsed.port === "" &&
            trustedDomain
        );

    } catch {
        return false;
    }
}



// Safely render basic Markdown formatting
function renderFormattedMessage(element, message) {
    const pattern =
        /\[([^\]\n]+)\]\(([^)\s]+)\)|\*\*([^*\n]+)\*\*|(https:\/\/[^\s<>"']+)/g;

    let lastIndex = 0;

    for (const match of message.matchAll(pattern)) {

        // Preserve ordinary text
        element.appendChild(
            document.createTextNode(
                message.slice(lastIndex, match.index)
            )
        );

        // Handle Markdown links and plain HTTPS URLs
        if (match[1] !== undefined || match[4]) {

            const originalUrl = match[2] || match[4];

            const url = match[4]
                ? originalUrl.replace(/[.,;!?]+$/, "")
                : originalUrl;

            const label = match[1] || url;

            if (isSafeLink(url)) {
                const link = document.createElement("a");

                link.href = url;
                link.textContent = label;
                link.target = "_blank";
                link.rel = "noopener noreferrer";
                link.className = "support-link";

                element.appendChild(link);

                if (match[4]) {
                    element.appendChild(
                        document.createTextNode(
                            originalUrl.slice(url.length)
                        )
                    );
                }

            } else {
                element.appendChild(
                    document.createTextNode(
                        label + " [Link blocked]"
                    )
                );
            }

        // Handle bold Markdown text
        } else if (match[3] !== undefined) {

            const strong = document.createElement("strong");

            strong.textContent = match[3];

            element.appendChild(strong);
        }

        lastIndex = match.index + match[0].length;
    }

    // Preserve remaining text
    element.appendChild(
        document.createTextNode(
            message.slice(lastIndex)
        )
    );
}


// Display chat messages
function addMessage(message, type) {
    const element = document.createElement("div");

    element.className = `message ${type}`;

    if (type === "assistant") {
        renderFormattedMessage(element, message);
    } else {
        element.textContent = message;
    }

    chatBox.appendChild(element);
    chatBox.scrollTop = chatBox.scrollHeight;
}



// Store recent conversation messages
function rememberMessage(role, content) {
    conversationHistory.push({
        role: role,
        content: content.slice(0, 2000)
    });

    conversationHistory = conversationHistory.slice(
        -MAX_HISTORY
    );
}


// Update agent status
function updateAgent(agent, status) {
    const cardId = agentCards[agent];

    if (!cardId) return;

    const card = document.getElementById(cardId);

    card.classList.remove(
        "running",
        "completed",
        "approved",
        "rejected"
    );

    const statusClass = status.toLowerCase();

    if ([
        "running",
        "completed",
        "approved",
        "rejected"
    ].includes(statusClass)) {
        card.classList.add(statusClass);
    }

    card.querySelector(".agent-status").textContent = status;
}


// Reset the workflow display
function resetWorkflow() {
    Object.keys(agentCards).forEach(agent => {
        updateAgent(agent, "Waiting");
    });

    activityLog.textContent = "";
    workflowStatus.textContent = "Processing";
    revisionCount.textContent = "0";
    feedbackPanel.hidden = true;
}


// Close the current support session
function closeSession(status = "Session closed") {
    conversationHistory = [];
    lastProblem = "";

    feedbackPanel.hidden = true;
    workflowStatus.textContent = status;

    userInput.value = "";
}


// Display agent activity
function displayActivity(activity) {
    activityLog.textContent = "";

    if (!activity || activity.length === 0) {
        activityLog.textContent = "No agent activity.";
        return;
    }

    activity.forEach(event => {
        updateAgent(event.agent, event.status);

        const entry = document.createElement("div");
        entry.className = "activity-entry";

        let details = `${event.agent}\n`;
        details += `Status: ${event.status}\n`;

        if (event.tool) {
            details += `Tool: ${event.tool}\n`;
        }

        if (event.revision !== undefined) {
            details += `Revision: ${event.revision}\n`;
        }

        if (event.output) {
            details += "\nOutput:\n";

            if (typeof event.output === "object") {
                details += JSON.stringify(
                    event.output, null, 2
                );
            } else {
                details += event.output;
            }
        }

        entry.textContent = details;
        activityLog.appendChild(entry);
    });

    activityLog.scrollTop = activityLog.scrollHeight;
}


// Send a message to the Flask backend
async function sendProblem(problem) {
    if (busy) return;

    if (!problem.trim()) {
        addMessage(
            "Please describe your computer problem.",
            "error"
        );
        return;
    }

    if (problem.length > 2000) {
        addMessage(
            "Please shorten your problem description.",
            "error"
        );
        return;
    }

    busy = true;

    // Preserve the current session state
    const previousFeedbackVisible = !feedbackPanel.hidden;
    const previousWorkflowStatus = workflowStatus.textContent;

    addMessage(problem, "user");
    resetWorkflow();

    userInput.value = "";
    sendButton.disabled = true;
    userInput.disabled = true;
    loading.hidden = false;

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: problem,
                history: conversationHistory
            })
        });

        const result = await response.json();

        displayActivity(result.activity);

        workflowStatus.textContent = result.status;
        revisionCount.textContent = result.revisions ?? 0;

        // Handle greetings and acknowledgments
        if (
            result.status === "greeting" ||
            result.status === "acknowledgment"
        ) {
            addMessage(result.message, "assistant");

            // Preserve existing conversation memory
            // and pending resolution buttons.
            feedbackPanel.hidden = !previousFeedbackVisible;

            if (conversationHistory.length > 0) {
                workflowStatus.textContent =
                    previousWorkflowStatus;
            } else {
                workflowStatus.textContent =
                    "Ready";
            }

        // Handle automatic session closure
        } else if (result.status === "closed") {
            addMessage(result.message, "assistant");

            closeSession("Session closed");

        // Handle approved troubleshooting solutions
        } else if (result.status === "approved") {
            lastProblem = problem;

            const assistantResponse =
                result.message + "\n\n" + result.solution;

            addMessage(assistantResponse, "assistant");

            rememberMessage("user", problem);
            rememberMessage("assistant", assistantResponse);

            feedbackPanel.hidden = false;

        // Handle clarification questions
        } else if (result.status === "clarification") {
            lastProblem = problem;

            addMessage(result.message, "assistant");

            rememberMessage("user", problem);
            rememberMessage("assistant", result.message);

            feedbackPanel.hidden = true;

        // Handle errors and escalation
        } else {
            const errorMessage =
                result.message ||
                "Unable to complete the request.";

            addMessage(errorMessage, "error");

            if (result.status === "escalated") {
                lastProblem = problem;

                rememberMessage("user", problem);
                rememberMessage("assistant", errorMessage);
            }
        }

    } catch (error) {
        workflowStatus.textContent = "Connection error";

        addMessage(
            "Unable to connect to the server. Please try again.",
            "error"
        );

    } finally {
        busy = false;
        sendButton.disabled = false;
        userInput.disabled = false;
        loading.hidden = true;
        userInput.focus();
    }
}


// Handle chat submission
chatForm.addEventListener("submit", event => {
    event.preventDefault();

    sendProblem(userInput.value.trim());
});


// Handle successful resolution
resolvedButton.addEventListener("click", () => {
    if (busy) return;

    addMessage("Yes, my problem is resolved.", "user");

    addMessage(
        "Great! Your IT support session is complete.",
        "assistant"
    );

    closeSession("Resolved");
});


// Handle unresolved problems
unresolvedButton.addEventListener("click", () => {
    if (busy) return;

    addMessage("No, I still need help.", "user");

    addMessage(
        "Please describe which troubleshooting steps " +
        "you tried and what happened.",
        "assistant"
    );

    workflowStatus.textContent = "Awaiting feedback";
    feedbackPanel.hidden = true;

    rememberMessage(
        "user",
        "The previous solution did not resolve my problem."
    );

    userInput.value = "";

    userInput.focus();

    userInput.setSelectionRange(
        userInput.value.length,
        userInput.value.length
    );
});
