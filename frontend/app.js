// Configuration
const API_ENDPOINT = 'https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting';

// DOM Elements
const meetingTitleInput = document.getElementById('meetingTitle');
const transcriptTextarea = document.getElementById('transcript');
const charCountSpan = document.getElementById('charCount');
const summarizeBtn = document.getElementById('summarizeBtn');
const clearBtn = document.getElementById('clearBtn');
const sampleBtn = document.getElementById('sampleBtn');
const copyBtn = document.getElementById('copyBtn');
const exportJsonBtn = document.getElementById('exportJsonBtn');
const exportTextBtn = document.getElementById('exportTextBtn');
const saveToS3Checkbox = document.getElementById('saveToS3');

const resultSection = document.getElementById('resultSection');
const errorSection = document.getElementById('errorSection');
const errorMessage = document.getElementById('errorMessage');
const s3StorageSection = document.getElementById('s3StorageSection');
const s3TranscriptKey = document.getElementById('s3TranscriptKey');
const s3SummaryKey = document.getElementById('s3SummaryKey');

// Summary elements
const summaryTitle = document.getElementById('summaryTitle');
const executiveSummary = document.getElementById('executiveSummary');
const discussionPoints = document.getElementById('discussionPoints');
const decisions = document.getElementById('decisions');
const actionItems = document.getElementById('actionItems');
const risks = document.getElementById('risks');
const followUp = document.getElementById('followUp');
const risksSection = document.getElementById('risksSection');
const followUpSection = document.getElementById('followUpSection');

let currentSummary = null;

// Sample transcript
const SAMPLE_TRANSCRIPT = `Today we discussed the migration to AWS Bedrock for our AI workloads. The team raised concerns about API Gateway latency issues we've been experiencing. 

Sarah proposed implementing Redis caching to improve performance. After discussion, we decided to proceed with a Redis proof of concept next sprint. 

Action items:
- DevOps will configure the test environment by next week
- Backend team needs to measure current API Gateway latency under load this week
- We need to confirm which Bedrock model to use for the summarization prototype

There's some uncertainty around our current API performance baseline which could be a blocker. We'll follow up on the caching results and Bedrock model selection in next week's meeting.`;

// Character counter
transcriptTextarea.addEventListener('input', () => {
    const length = transcriptTextarea.value.length;
    charCountSpan.textContent = length.toLocaleString();
    
    if (length > 100000) {
        charCountSpan.style.color = 'var(--error-color)';
    } else if (length > 80000) {
        charCountSpan.style.color = 'var(--warning-color)';
    } else {
        charCountSpan.style.color = 'var(--text-secondary)';
    }
});

// Clear button
clearBtn.addEventListener('click', () => {
    meetingTitleInput.value = '';
    transcriptTextarea.value = '';
    charCountSpan.textContent = '0';
    if (saveToS3Checkbox) saveToS3Checkbox.checked = false;
    hideResults();
    hideError();
    hideS3Storage();
});

// Sample button
sampleBtn.addEventListener('click', () => {
    meetingTitleInput.value = 'Weekly Engineering Sync';
    transcriptTextarea.value = SAMPLE_TRANSCRIPT;
    transcriptTextarea.dispatchEvent(new Event('input'));
    hideResults();
    hideError();
    hideS3Storage();
});

// Summarize button
summarizeBtn.addEventListener('click', async () => {
    const transcript = transcriptTextarea.value.trim();
    
    if (!transcript) {
        showError('Please enter a meeting transcript.');
        return;
    }
    
    if (transcript.length < 10) {
        showError('Transcript is too short. Please provide meaningful meeting content.');
        return;
    }
    
    if (transcript.length > 100000) {
        showError('Transcript is too long. Maximum 100,000 characters allowed.');
        return;
    }
    
    await generateSummary(transcript);
});

// Generate summary
async function generateSummary(transcript) {
    hideError();
    hideResults();
    setLoading(true);
    
    const requestBody = {
        transcript: transcript
    };
    
    const title = meetingTitleInput.value.trim();
    if (title) {
        requestBody.meeting_title = title;
    }
    
    if (saveToS3Checkbox && saveToS3Checkbox.checked) {
        requestBody.save_to_s3 = true;
    }
    
    try {
        const response = await fetch(API_ENDPOINT, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestBody)
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.message || 'Failed to generate summary');
        }
        
        if (data.status === 'success' && data.meeting_summary) {
            currentSummary = data.meeting_summary;
            displaySummary(data.meeting_summary);
            
            // Display S3 storage info if available
            if (data.storage) {
                displayS3Storage(data.storage);
            } else {
                hideS3Storage();
            }
        } else {
            throw new Error('Invalid response format');
        }
        
    } catch (error) {
        console.error('Error:', error);
        showError(`Failed to generate summary: ${error.message}`);
    } finally {
        setLoading(false);
    }
}

// Display summary
function displaySummary(summary) {
    // Meeting title
    summaryTitle.textContent = summary.meeting_title || 'Untitled Meeting';
    
    // Executive summary
    executiveSummary.textContent = summary.executive_summary || 'No summary available';
    
    // Discussion points
    displayList(discussionPoints, summary.key_discussion_points);
    
    // Decisions
    displayList(decisions, summary.decisions_made);
    
    // Action items
    displayActionItems(summary.action_items);
    
    // Risks
    if (summary.risks_blockers && summary.risks_blockers.length > 0) {
        displayList(risks, summary.risks_blockers);
        risksSection.style.display = 'block';
    } else {
        risksSection.style.display = 'none';
    }
    
    // Follow-up
    if (summary.follow_up_topics && summary.follow_up_topics.length > 0) {
        displayList(followUp, summary.follow_up_topics);
        followUpSection.style.display = 'block';
    } else {
        followUpSection.style.display = 'none';
    }
    
    resultSection.style.display = 'block';
    resultSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Display list items
function displayList(element, items) {
    element.innerHTML = '';
    
    if (!items || items.length === 0) {
        element.innerHTML = '<li style="color: var(--text-secondary); font-style: italic;">None</li>';
        return;
    }
    
    items.forEach(item => {
        const li = document.createElement('li');
        li.textContent = item;
        element.appendChild(li);
    });
}

// Display action items
function displayActionItems(items) {
    actionItems.innerHTML = '';
    
    if (!items || items.length === 0) {
        actionItems.innerHTML = '<p style="color: var(--text-secondary); font-style: italic;">No action items</p>';
        return;
    }
    
    items.forEach(item => {
        const div = document.createElement('div');
        div.className = 'action-item';
        
        div.innerHTML = `
            <div class="action-item-header">
                <span class="action-owner">👤 ${item.owner || 'Unassigned'}</span>
                <span class="action-deadline">📅 ${item.deadline || 'No deadline'}</span>
            </div>
            <div class="action-task">${item.task || 'No task description'}</div>
        `;
        
        actionItems.appendChild(div);
    });
}

// Copy JSON
copyBtn.addEventListener('click', () => {
    if (!currentSummary) return;
    
    const json = JSON.stringify(currentSummary, null, 2);
    navigator.clipboard.writeText(json).then(() => {
        const originalText = copyBtn.textContent;
        copyBtn.textContent = '✓ Copied!';
        copyBtn.style.background = 'var(--success-color)';
        
        setTimeout(() => {
            copyBtn.textContent = originalText;
            copyBtn.style.background = '';
        }, 2000);
    });
});

// Export JSON
exportJsonBtn.addEventListener('click', () => {
    if (!currentSummary) return;
    
    const json = JSON.stringify(currentSummary, null, 2);
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `meeting-summary-${Date.now()}.json`;
    a.click();
    URL.revokeObjectURL(url);
});

// Export Text
exportTextBtn.addEventListener('click', () => {
    if (!currentSummary) return;
    
    let text = `MEETING SUMMARY\n`;
    text += `${'='.repeat(50)}\n\n`;
    text += `Meeting Title: ${currentSummary.meeting_title}\n\n`;
    text += `Executive Summary:\n${currentSummary.executive_summary}\n\n`;
    
    text += `Key Discussion Points:\n`;
    currentSummary.key_discussion_points?.forEach(point => {
        text += `  • ${point}\n`;
    });
    text += `\n`;
    
    text += `Decisions Made:\n`;
    currentSummary.decisions_made?.forEach(decision => {
        text += `  • ${decision}\n`;
    });
    text += `\n`;
    
    text += `Action Items:\n`;
    currentSummary.action_items?.forEach(item => {
        text += `  • ${item.owner}: ${item.task} (Due: ${item.deadline})\n`;
    });
    text += `\n`;
    
    if (currentSummary.risks_blockers?.length > 0) {
        text += `Risks / Blockers:\n`;
        currentSummary.risks_blockers.forEach(risk => {
            text += `  • ${risk}\n`;
        });
        text += `\n`;
    }
    
    if (currentSummary.follow_up_topics?.length > 0) {
        text += `Follow-up Topics:\n`;
        currentSummary.follow_up_topics.forEach(topic => {
            text += `  • ${topic}\n`;
        });
    }
    
    const blob = new Blob([text], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `meeting-summary-${Date.now()}.txt`;
    a.click();
    URL.revokeObjectURL(url);
});

// Helper functions
function setLoading(loading) {
    summarizeBtn.disabled = loading;
    const btnText = summarizeBtn.querySelector('.btn-text');
    const btnLoader = summarizeBtn.querySelector('.btn-loader');
    
    if (loading) {
        btnText.style.display = 'none';
        btnLoader.style.display = 'flex';
    } else {
        btnText.style.display = 'block';
        btnLoader.style.display = 'none';
    }
}

function showError(message) {
    errorMessage.textContent = message;
    errorSection.style.display = 'block';
    errorSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function hideError() {
    errorSection.style.display = 'none';
}

function hideResults() {
    resultSection.style.display = 'none';
}

function displayS3Storage(storage) {
    if (storage.transcript_key) {
        s3TranscriptKey.textContent = storage.transcript_key;
    }
    if (storage.summary_key) {
        s3SummaryKey.textContent = storage.summary_key;
    }
    s3StorageSection.style.display = 'block';
}

function hideS3Storage() {
    s3StorageSection.style.display = 'none';
}
