```architecture
 .                    ┌────────────────────────┐
  .                   │  Twitch / Discord Chat │
   .                  └─────────┬──────────────┘
    .                           │ Incoming messages / emotes
     .                          ▼
      .               ┌────────────────────────┐
       .              │   Event Listener /     │
        .             │     Chat Parser        │
         .            └─────────┬──────────────┘
          .                     │ Parsed message / context
           .                    ▼
            .         ┌────────────────────────┐
             .        │     Core AI Engine     │
              .       │  (LLM Conversation)    │
               .      └─────────┬──────────────┘
                .               │ Generated response
                 .              ▼
                  .   ┌────────────────────────┐
                   .  │ Emotion / Sentiment    │
                    . │   Detector Module      │
                     .└─────────┬──────────────┘
                       .        │ Detected emotion
                      .         ▼
                     .┌────────────────────────┐
                    . │ Animation Pipeline     │
                   .  │ (Avatar expressions &  │
                  .   │   lip-sync / gestures) │
                 .    └─────────┬──────────────┘
                .               │ Animation & expression triggers
               .                ▼
              .       ┌────────────────────────┐
             .        │  TTS Engine (ElevenLabs│
            .         │  / Coqui TTS)          │
           .          └─────────┬──────────────┘
          .                     │ Audio output
         .                      ▼
        .             ┌────────────────────────┐
       .              │ OBS / Streaming Client │
      .               │ (Scene, overlay, audio)│
     .                └─────────┬──────────────┘
    .                           │ Live stream
   .                            ▼
  .                   ┌────────────────────────┐
 .                    │  Audience / Viewers    │
.                     └────────────────────────┘
---
