# Webex Contact Center: AI Documentation & Schema Reference

This document is an automated structured reference of all API endpoints under **Webex Contact Center: AI**, including OpenAPI specifications, HTTP methods, paths, parameters, request body schemas, and response schemas.

## Table of Contents

- [1. AI: Agent Summaries](#1-ai--agent-summaries)
- [2. AI: Agent Wellbeing Events](#2-ai--agent-wellbeing-events)
- [3. AI: Virtual Agent](#3-ai--virtual-agent)

---

## 1. AI: Agent Summaries

### 1.1 Agent Summaries: List summaries

**Endpoint:** `POST /generated-summaries/search`

Lists summaries based on the requested search type.

#### Request Body Schema

```json
{
  "description": "List summaries based on the given search type.",
  "oneOf": [
    {
      "type": "object",
      "required": [
        "orgId",
        "searchType"
      ],
      "properties": {
        "orgId": {
          "type": "string",
          "description": "The unique identifier of the organization to which the summarized interactions belong."
        },
        "searchType": {
          "type": "string",
          "enum": [
            "ORGANIZATION"
          ],
          "description": "The type of search to be performed. Valid values are 'ORGANIZATION'"
        }
      },
      "$$ref": "#/components/schemas/SummaryListByOrganizationRequest"
    },
    {
      "type": "object",
      "required": [
        "orgId",
        "interactionId",
        "searchType"
      ],
      "properties": {
        "orgId": {
          "type": "string",
          "description": "The unique identifier of the organization to which the summarized interactions belong."
        },
        "interactionId": {
          "type": "string",
          "description": "The unique identifier of a specific interaction."
        },
        "searchType": {
          "type": "string",
          "enum": [
            "INTERACTION"
          ],
          "description": "The type of search to be performed."
        }
      },
      "$$ref": "#/components/schemas/SummaryListByInteractionRequest"
    },
    {
      "type": "object",
      "required": [
        "orgId",
        "agentCiUserId",
        "searchType"
      ],
      "properties": {
        "orgId": {
          "type": "string",
          "description": "The unique identifier of the organization to which the summarized interactions belong."
        },
        "agentCiUserId": {
          "type": "string",
          "description": "The CI (Common Identity) user ID of the agent associated with the summaries."
        },
        "searchType": {
          "type": "string",
          "enum": [
            "AGENT"
          ],
          "description": "The type of search to be performed."
        }
      },
      "$$ref": "#/components/schemas/SummaryListByAgentRequest"
    }
  ],
  "$$ref": "#/components/schemas/SummaryListRequest"
}
```

#### Responses

- **`200`** — Successful operation
  ```json
  {
    "type": "object",
    "properties": {
      "orgId": {
        "type": "string",
        "description": "The unique identifier of the organization to which the summarized interactions belong."
      },
      "agentCiUserId": {
        "type": "string",
        "description": "The CI (Common Identity) user ID of the agent associated with the summaries. Present when searchType is AGENT; otherwise null.",
        "nullable": true
      },
      "interactionId": {
        "type": "string",
        "description": "The unique identifier of a specific interaction. Present when searchType is INTERACTION; otherwise null.",
        "nullable": true
      },
      "queueId": {
        "type": "string",
        "description": "The queue ID (reserved for future use).",
        "nullable": true
      },
      "searchType": {
        "type": "string",
        "description": "The type of search to be performed.",
        "enum": [
          "ORGANIZATION",
          "INTERACTION",
          "AGENT"
        ],
        "$$ref": "#/components/schemas/SearchType"
      },
      "summaries": {
        "type": "object",
        "description": "Map of summaries keyed by feature type (POST_CALL, MID_CALL). Each feature maps summary identifiers to their summary fields.",
        "properties": {
          "POST_CALL": {
            "type": "object",
            "description": "Post-call summaries keyed by summary identifier.",
            "additionalProperties": {
              "type": "object",
              "properties": {
                "initialContactReason": {
                  "type": "string",
                  "description": "The primary issue or request the customer contacted you about at the start of the interaction."
                },
                "additionalContext": {
                  "type": "string",
                  "description": "Relevant background details shared during the conversation that help explain the situation."
                },
                "additionalContactReasons": {
                  "type": "string",
                  "description": "Any new or secondary issues raised after the initial reason for contact."
                },
                "keyActionsTaken": {
                  "type": "string",
                  "description": "The main steps the agent took to investigate, resolve, or address the customer's request."
                },
                "nextSteps": {
                  "type": "string",
                  "description": "Clear follow-up actions and expected outcomes agreed upon before ending the interaction."
                },
                "chosenWrapUpCode": {
                  "type": "string",
                  "description": "The wrap-up reason code that was ultimately selected by the agent at the end of the interaction."
                },
                "proposedWrapUpCodes": {
                  "type": "array",
                  "nullable": true,
                  "description": "A list of wrap-up reasons suggested by the AI based on the interaction content. Each object contains a name field. Can return null, 1, or 2 objects.",
                  "items": {
                    "type": "object",
                    "properties": {
                      "name": {
                        "type": "string",
                        "description": "The name of the proposed wrap-up reason."
                      }
                    },
                    "$$ref": "#/components/schemas/ProposedWrapUpCode"
                  }
                }
              },
              "$$ref": "#/components/schemas/PostCallSummary"
            }
          },
          "MID_CALL": {
            "type": "object",
            "description": "Mid-call summaries keyed by summary identifier.",
            "additionalProperties": {
              "type": "object",
              "properties": {
                "reasonForTransferOrConsult": {
                  "type": "string",
                  "description": "The specific reason the interaction is being transferred or consulted."
                },
                "additionalContext": {
                  "type": "string",
                  "description": "Important information already gathered that the next agent needs to continue smoothly."
                },
                "keyActionsTaken": {
                  "type": "string",
                  "description": "Steps completed so far in the interaction before the transfer or consult occurred."
                }
              },
              "$$ref": "#/components/schemas/MidCallSummary"
            }
          }
        }
      }
    },
    "example": {
      "interactionId": null,
      "orgId": "acc80d18-b1fb-4261-b44e-a46435eea1da",
      "searchType": "ORGANIZATION",
      "agentCiUserId": null,
      "summaries": {
        "POST_CALL": {
          "acc80d18-b1fb-4261-b44e-a46435eea1da:1bf3bd99-633b-401a-a3d4-61157a446809:c47d7c08-0776-4e38-a6bb-751d933a0c5d": {
            "initialContactReason": "Broken tools appointment request",
            "additionalContext": "Customer mentioned they had previously tried to fix the tools themselves but were unsuccessful.",
            "additionalContactReasons": "Customer also asked about warranty coverage for the broken tools.",
            "keyActionsTaken": "Scheduled an appointment with Doctor Petrophe for the caller",
            "nextSteps": "Confirm appointment details via email and follow up on warranty inquiry.",
            "chosenWrapUpCode": "Appointment Scheduled",
            "proposedWrapUpCodes": [
              {
                "name": "Appointment Scheduled"
              },
              {
                "name": "Service Request"
              }
            ]
          }
        },
        "MID_CALL": {
          "acc80d18-b1fb-4261-b44e-a46435eea1da:9d2a7879-8957-4cd6-a39c-46d4f21eaea5:c47d7c08-0776-4e38-a6bb-751d933a0c5d": {
            "reasonForTransferOrConsult": "The caller wants to purchase fifteen tickets for an upcoming match but the current agent needs to check with teammates for ticket availability, requiring a transfer to another agent who can assist with ticket sales.",
            "additionalContext": "The match will take place next weekend at 6 PM, and the caller is part of a group looking to buy a large number of tickets.",
            "keyActionsTaken": "Checked the match schedule\\nInquired about the number of tickets needed\\nInitiated a transfer to check ticket availability with teammates"
          }
        }
      },
      "queueId": null
    },
    "$$ref": "#/components/schemas/SummaryListResponse"
  }
  ```
- **`400`** — Validation Error
- **`401`** — Unauthorized Operation
- **`403`** — Forbidden Operation
- **`429`** — Too many requests have been sent in a given amount of time and the request has been rate limited.
- **`500`** — An Unexpected Error Occurred

---

## 2. AI: Agent Wellbeing Events

### 2.1 Agent Wellbeing Events: Record the realtime burnout events

**Endpoint:** `POST /v1/agentburnout/action`

The endpoint need to be invoked by Partners and Third-Party that will subscribe to the Agent Burnout system, in order to take certain action based on the agent burnout index calculated.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `X-ORGANIZATION-ID` | `header` | `string` | Yes | Organization ID to be used for this operation. The specified security token must have permission to interact with the organization. |

#### Request Body Schema

Record the action taken by integrating partners.

```json
{
  "type": "object",
  "properties": {
    "interactionId": {
      "type": "string",
      "description": "A unique identifier for each interaction or contact within the contact center.",
      "example": "fb53f6d1-5535-4ac8-b081-53834e17d6f5"
    },
    "agentId": {
      "type": "string",
      "description": "The identifier for the agent whose burnout index has been calculated.",
      "example": "fb53f6d1-5535-4ac8-b081-53834e17d6f5"
    },
    "clientId": {
      "type": "string",
      "description": "The name of the client initiating the action related to the agent burnout index. The name is limited to a maximum of 20 characters.",
      "example": "Acme"
    },
    "actionType": {
      "type": "string",
      "description": "Specifies the type of action initiated based on the agent burnout index",
      "example": "Break Played, Supervisor Notified, etc."
    },
    "actionDateType": {
      "type": "object",
      "description": "The Epoch timestamp indicating the precise time at which the action was executed.",
      "example": 1617536244000
    }
  },
  "$$ref": "#/components/schemas/ActionRequest"
}
```

#### Responses

- **`200`** — Successful operation
  ```json
  {
    "type": "object",
    "properties": {
      "data": {
        "type": "object",
        "description": "The data object contains the details of the action taken.",
        "properties": {
          "id": {
            "type": "string",
            "description": "A unique identifier for the action taken.",
            "example": "fb53f6d1-5535-4ac8-b081-53834e17d6f5"
          },
          "interactionId": {
            "type": "string",
            "description": "A unique identifier for each interaction or contact within the contact center.",
            "example": "fb53f6d1-5535-4ac8-b081-53834e17d6f5"
          },
          "orgId": {
            "type": "string",
            "description": "The organization ID to which the agent belongs.",
            "example": "f53c8b54-46ca-43f6-ba05-08426a46e23d"
          },
          "agentId": {
            "type": "string",
            "description": "The identifier for the agent whose burnout index has been calculated.",
            "example": "fb53f6d1-5535-4ac8-b081-53834e17d6f5"
          },
          "clientId": {
            "type": "string",
            "description": "The name of the client initiating the action related to the agent burnout index. The name is limited to a maximum of 20 characters.",
            "example": "Acme"
          },
          "actionType": {
            "type": "string",
            "description": "Specifies the type of action initiated based on the agent burnout index",
            "example": "Break Played, Supervisor Notified, etc."
          },
          "actionDateTime": {
            "type": "integer",
            "description": "The Epoch timestamp indicating the precise time at which the action was executed.",
            "format": "int64",
            "example": 1617536244000
          },
          "createdDateTime": {
            "type": "integer",
            "description": "The Epoch timestamp indicating the time when the action was created.",
            "format": "int64",
            "example": 1617536244000
          }
        }
      },
      "trackingId": {
        "type": "string",
        "description": "The unique tracking ID for this request.",
        "example": "fb53f6d1-5535-4ac8-b081-53834e17d6f5"
      }
    },
    "$$ref": "#/components/schemas/ActionResponse"
  }
  ```
- **`400`** — Validation Error
- **`401`** — Unauthorized Operation
- **`403`** — Forbidden Operation
- **`429`** — Too many requests have been sent in a given amount of time and the request has been rate limited.
- **`500`** — An Unexpected Error Occurred

---

### 2.2 Agent Wellbeing Events: Subscribe for realtime burnout events

**Endpoint:** `POST /v1/agentburnout/subscribe`

This endpoint provides real-time burnout events that are generated for agents belonging to the organization. It gives us a WebSocket URL to which we can connect to receive the real-time burnout events.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `X-ORGANIZATION-ID` | `header` | `string` | Yes | Organization ID to be used for this operation. The specified security token must have permission to interact with the organization. |

#### Request Body Schema

Subscribes to the realtime burnout events.

```json
{
  "type": "object",
  "properties": {
    "clientType": {
      "type": "string",
      "description": "The Client Type is used to identify the client who is subscribing to the real-time feed. We suggest following the convention of ClientName_TypeOfClient. Maximum length 20 characters.",
      "example": "acme_wellness"
    }
  },
  "$$ref": "#/components/schemas/SubscriptionRequest"
}
```

#### Responses

- **`200`** — Successful operation
  ```json
  {
    "type": "object",
    "properties": {
      "data": {
        "type": "object",
        "description": "The data object contains the details of the subscription.",
        "properties": {
          "subscriptionId": {
            "type": "string",
            "description": "The unique subscription ID. Can be used for tracking purposes.",
            "example": "acme_wellness-5e67a820-0855-44f3-86df-348a88f784b6"
          },
          "websocketUrl": {
            "type": "string",
            "description": "The websocket URL provides the real-time Agent Burnout Index for the subscribed organization.",
            "example": "wss://api.intgus1.ciscoccservice.com/v1/realtime/subscription/acme_wellness-5e67a820-0855-44f3-86df-348a88f784b6"
          }
        }
      },
      "trackingId": {
        "type": "string",
        "description": "The unique tracking ID for this request.",
        "example": "fb53f6d1-5535-4ac8-b081-53834e17d6f5"
      }
    },
    "$$ref": "#/components/schemas/SubscriptionResponse"
  }
  ```
- **`400`** — Validation Error
- **`401`** — Unauthorized Operation
- **`403`** — Forbidden Operation
- **`429`** — Too many requests have been sent in a given amount of time and the request has been rate limited.
- **`500`** — An Unexpected Error Occurred

---

## 3. AI: Virtual Agent

### 3.1 Virtual Agent: Virtual Agents Transcript and Call Summary

**Endpoint:** ` /docs/api/v1/virtual-agent/virtual-agents-transcript-and-call-summary`

---
