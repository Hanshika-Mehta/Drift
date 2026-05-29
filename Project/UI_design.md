# UI_Design.md

# Freelancer Admin Automation Chatbot — UI Design System

## Overview

This document defines the UI/UX design specifications for the Freelancer Admin Automation Chatbot built using Streamlit.

The goal is to create a premium SaaS-style conversational AI interface where freelancers can manage:

* Proposals
* Invoices
* Payment reminders
* Client conversations

The application should feel modern, minimal, intelligent, and production-ready.

---

# Design Philosophy

The interface should feel like:

* ChatGPT
* Linear
* Notion
* Modern AI SaaS products

Primary UX principles:

* Conversational-first
* Minimal distractions
* Smooth interactions
* Spacious layout
* Elegant typography
* Clear visual hierarchy

---

# Technology Stack

Frontend:

* Streamlit
* Python
* Custom CSS
* Session State

Future Integrations:

* OpenAI API
* Gmail SMTP
* Database
* PDF/DOCX generation

---

# Global Styling

## Theme

Light mode only.

Background:

```css
background: #F7F8FC;
```

Primary Accent:

```css
#5B3FD8
```

Secondary Purple:

```css
#EFEAFF
```

Borders:

```css
#ECECF3
```

Text Primary:

```css
#111827
```

Text Secondary:

```css
#6B7280
```

---

# Typography

Use Inter font globally.

```css
* {
  font-family: 'Inter', sans-serif;
}
```

Typography scale:

| Element         | Size | Weight |
| --------------- | ---- | ------ |
| Main Heading    | 36px | 700    |
| Section Heading | 22px | 600    |
| Card Title      | 16px | 600    |
| Body Text       | 15px | 400    |
| Small Text      | 12px | 400    |

---

# Layout Structure

## App Layout

Two-column layout:

* Left Sidebar
* Main Chat Area

Container:

```css
max-width: 1600px;
margin: auto;
padding: 24px;
```

---

# Sidebar Design

Width:

```css
320px
```

Background:

```css
#FFFFFF
```

Border:

```css
1px solid #ECECF3
```

Height:

```css
100vh
```

Padding:

```css
24px
```

Sidebar should remain fixed/sticky.

---

# Sidebar Sections

## 1. Logo Section

Contains:

* Bot icon
* Application title
* Subtitle

Styles:

```css
font-size: 28px;
font-weight: 700;
```

Subtitle:

```css
font-size: 14px;
color: #6B7280;
```

---

## 2. New Conversation Button

Button Design:

```css
background: #5B3FD8;
color: white;
border-radius: 14px;
height: 52px;
```

Hover:

```css
background: #4B2FC5;
transition: 0.2s ease;
```

Shadow:

```css
box-shadow: 0 8px 24px rgba(91,63,216,0.18);
```

---

## 3. Conversation History

Conversation cards:

```css
border-radius: 14px;
padding: 14px;
margin-bottom: 10px;
```

Selected card:

```css
background: #F3F0FF;
border-left: 4px solid #5B3FD8;
```

Hover:

```css
background: #FAFAFD;
border: 1px solid #D8DCEF;
```

---

## 4. Quick Actions Card

Card Style:

```css
background: white;
border-radius: 18px;
padding: 20px;
border: 1px solid #ECECF3;
```

Buttons:

```css
border-radius: 12px;
height: 42px;
border: 1px solid #E5E7EB;
```

Hover:

```css
border-color: #5B3FD8;
color: #5B3FD8;
```

---

## 5. Data Overview Card

Metrics:

* Total Clients
* Total Invoices
* Unpaid Invoices
* Total Proposals
* Overdue Reminders

Badge Styles:

```css
border-radius: 999px;
padding: 4px 10px;
font-weight: 600;
```

---

## 6. User Footer

Sticky bottom profile card.

Style:

```css
border-radius: 16px;
padding: 14px;
border: 1px solid #ECECF3;
background: white;
```

---

# Main Chat Area

Structure:

* Header
* Chat Messages
* Input Bar

Padding:

```css
32px
```

---

# Header Section

Contains:

* Main title
* Subtitle
* Clear Chat button
* Theme icon

Button Style:

```css
background: white;
border-radius: 12px;
border: 1px solid #E5E7EB;
height: 42px;
```

---

# Chat Thread

Scrollable vertical conversation area.

Height:

```css
calc(100vh - 220px)
```

Spacing:

```css
24px
```

---

# User Message Bubble

Right aligned.

Styles:

```css
background: #EFEAFF;
border-radius: 18px 18px 4px 18px;
padding: 16px 18px;
max-width: 520px;
```

Typography:

```css
font-size: 15px;
line-height: 1.6;
```

---

# AI Message Bubble

Left aligned.

Styles:

```css
background: white;
border: 1px solid #ECECF3;
border-radius: 18px;
padding: 18px;
max-width: 780px;
box-shadow: 0 4px 20px rgba(0,0,0,0.04);
```

---

# Typing Indicator

Animated 3-dot typing loader.

Animation:

```css
@keyframes pulse {
  0% { opacity: 0.4; }
  50% { opacity: 1; }
  100% { opacity: 0.4; }
}
```

Dots:

```css
background: #5B3FD8;
```

---

# Invoice Card

Embedded inside AI response.

Card:

```css
border-radius: 18px;
padding: 24px;
border: 1px solid #ECECF3;
```

Invoice Heading:

```css
font-size: 42px;
font-weight: 800;
color: #5B3FD8;
```

Table Header:

```css
background: #5B3FD8;
color: white;
```

Buttons:

* Edit
* Download PDF
* Download DOCX
* Send Email

Button Radius:

```css
12px
```

Button Height:

```css
42px
```

---

# Proposal Card

Contains:

* Scope
* Deliverables
* Timeline
* Pricing

Uses same visual structure as Invoice card.

---

# Payment Reminder Card

Contains:

* Reminder draft
* Email preview
* Send Email button

Green Accent:

```css
#10B981
```

---

# Chat Input Area

Sticky bottom input.

Container:

```css
background: white;
border-radius: 18px;
border: 1px solid #E5E7EB;
padding: 14px 18px;
```

Input:

```css
border: none;
outline: none;
font-size: 15px;
```

Send Button:

```css
background: #5B3FD8;
border-radius: 999px;
height: 48px;
width: 48px;
```

Hover:

```css
transform: scale(1.03);
```

---

# Animations

Required animations:

* Fade in
* Slide up
* Hover lift
* Typing pulse

Example:

```css
transition: all 0.2s ease;
```

---

# Scrollbar Design

```css
::-webkit-scrollbar {
  width: 8px;
}

::-webkit-scrollbar-thumb {
  background: #D1D5DB;
  border-radius: 999px;
}
```

---

# Responsive Design

## Tablet

Sidebar partially collapses.

## Mobile

Sidebar becomes overlay drawer.

Buttons stack vertically.

Chat width becomes 100%.

---

# Engineering Architecture

The frontend should be modular.

Recommended structure:

```python
render_sidebar()
render_chat_messages()
render_invoice_card()
render_proposal_card()
render_payment_reminder()
render_input_bar()
```

Use:

* st.session_state
* reusable functions
* dynamic mock JSON
* future-ready architecture

---

# Placeholder Data

Use realistic mock objects.

Examples:

* Clients
* Proposals
* Invoices
* Reminder drafts
* Conversation history

Store as:

```python
list[dict]
```

This enables future DB/API replacement.

---

# Final UX Goal

The final application should feel:

* premium
* intelligent
* elegant
* conversational
* production-ready
* interactive
* modern

The user should feel like they are chatting with an AI business assistant rather than using a traditional dashboard.
