# Webex Contact Center: Media And Routing Documentation & Schema Reference

This document is an automated structured reference of all API endpoints under **Webex Contact Center: Media And Routing**, including OpenAPI specifications, HTTP methods, paths, parameters, request body schemas, and response schemas.

## Table of Contents

- [1. Media And Routing: Campaign Manager](#1-media-and-routing--campaign-manager)
- [2. Media And Routing: Captures](#2-media-and-routing--captures)

---

## 1. Media And Routing: Campaign Manager

### 1.1 Campaign Manager: Get Valid Campaign Times

**Endpoint:** `GET /v1/organization/{orgId}/getValidCampaignTimes`

Gets valid campaign times for a campaign and agent. This request is accepted for asynchronous processing. Requires 'cjp:user','cjp.config_write' scope and one of the following roles: 'cjp.admin','id_full_admin','atlas-portal.partner.salesadmin','atlas-portal.partner.provision_admin' for authorization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | The organization ID for which valid campaign times are being requested. |
| `campaignId` | `query` | `string` | Yes | The campaign ID for which valid campaign times are being requested. |
| `interactionId` | `query` | `string` | Yes | The unique identifier of the interaction associated with this request. |
| `agentId` | `query` | `string` | Yes | The agent ID for whom valid campaign times are being requested. |
| `trackingId` | `query` | `string` | No | Optional tracking identifier for request tracing. |

#### Responses

- **`200`** — The valid campaign times request was accepted for processing.
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 1.2 Campaign Manager: Start Campaign Request

**Endpoint:** `POST /v1/dialer/campaign`

A start campaign API allows businesses to programmatically start outbound campaigns using their own software applications. This type of API typically allows businesses to set up the parameters for a campaign, such as the list of phone numbers to call, the message or script to deliver, and the time of day or day of the week to call. Requires 'cjp.config_write' scope and one of the following roles: 'cjp.admin','id_full_admin','atlas-portal.partner.salesadmin','atlas-portal.partner.provision_admin' for authorization.

#### Request Body Schema

```json
{
  "required": [
    "id",
    "vendorVersion",
    "campaignType",
    "dialingRate",
    "entryPointId",
    "dialingListFetchURL",
    "outdialANI",
    "recordCount"
  ],
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "description": "The id represents the unique id with which the Campaign Request will be started, maximum length 64 characters.",
      "example": "SalesCampaign_Prog"
    },
    "vendorVersion": {
      "type": "string",
      "description": "Vendor specific information, maximum length 32 characters.",
      "example": "myCampaignManager"
    },
    "campaignType": {
      "type": "string",
      "description": "Type of campaign and campaignType should be one of \"progressive\", \"campaign\", \"predictive\", \"progressive_ivr\", \"predictive_ivr\" , \"preview_standard\", \"preview_direct\" ",
      "example": "Progressive"
    },
    "campaignName": {
      "type": "string",
      "description": "(Optional) Used if different than id, maximum length 64 characters.",
      "example": "campaign1"
    },
    "authToken": {
      "type": "string",
      "description": "(Not in use) The token needed by the dialer for querying records.",
      "example": "Bearer <AuthToken>"
    },
    "dialingRate": {
      "type": "number",
      "format": "float",
      "description": "Number of contacts to be dialed out per available Agent. For Progressive 1:1 Dialer, it will support for only 1 contact and for Progressive 1:N Dialer it can support upto 10 contacts to be dialed out per available Agent",
      "example": 1
    },
    "entryPointId": {
      "type": "string",
      "description": "Webex Contact Center outdial entry point, maximum length 36 characters.",
      "example": "510d198d-7aa7-4b75-a5ff-e61759f4f313"
    },
    "dialingListFetchURL": {
      "type": "string",
      "description": "URL the dialer will use to fetch the list of contacts to dial for the campaign from campaign manager, maximum length 1024 characters.",
      "example": "campaignMgr/v1/<campaignId>/dialinglist/"
    },
    "outdialANI": {
      "type": "string",
      "description": "The ANI (E164)  that will be presented to the customer. These must be restricted to the configured outdial Eps in Webex Contact Center, maximum length 50 characters.",
      "example": "9784330011"
    },
    "recordCount": {
      "type": "integer",
      "description": "Value to indicate the recordCount the Campaign Manager expects the dialer to be able to request, the maximum is 400. If the value is greater than 400 it will be set to the maximum when the request is processed.",
      "example": 50
    },
    "noAnswerRingLimit": {
      "type": "integer",
      "description": "(Optional) Number of seconds before a dialed call from the dialer is considered not answered, The range is from 16 to 80, default is 32. This field is not applicable for Direct preview campaigns.",
      "example": 32
    },
    "maxDialingRate": {
      "type": "number",
      "format": "float",
      "description": "Caps the maximum dialing rate per agent at this value. The range is from 1.0 to 10.0 , default is 1.0.",
      "example": 10
    },
    "abandonRatePercentage": {
      "type": "number",
      "format": "float",
      "description": "The percentage of calls that are allowed to be abandoned. The range is from 1.0 to 100.0 with a granularity of 0.1. The Default is 3.0",
      "example": 3
    },
    "predictiveCorrectionPace": {
      "type": "integer",
      "description": "A count of the number of live voice connections that must occur before the dialer adjusts. Increasing this number results in less frequent adjustments based on a larger sample size. The range is from 10 to 5000 , default is 70.",
      "example": 70
    },
    "predictiveGain": {
      "type": "number",
      "format": "float",
      "description": "The size of the adjustment to lines per agent each time an adjustment is made. Increasing this number results in larger per-agent adjustments. The range is 0.1 to 3.0 , default is 1.0.",
      "example": 2
    },
    "reservationPercentage": {
      "type": "integer",
      "description": "(Not in use) The percentage of agents to reserve within the queue associated with the campaign. The range is from 0 to 100 , default is 100",
      "example": 50
    },
    "callProgressAnalysisParams": {
      "type": "object",
      "description": "(Optional) Call Progressive Params details. This is used for Progressive 1:N Dialer.",
      "properties": {
        "cpaEnabled": {
          "type": "boolean",
          "description": "(Optional) Determines if CPA should execute the campaign, default is false.",
          "example": true
        },
        "amdEnabled": {
          "type": "boolean",
          "description": "(Optional) Determines if CPA should enable answering machine detection algorithm. cpaEnabled must be true when amdEnabled is set to true, default is false.",
          "example": true
        },
        "minSilencePeriod": {
          "type": "integer",
          "description": "(Optional) The minimum silence period (in ms) is required to classify a call as voice detected. The range is from 100 to 1000, default is 608.",
          "example": 608
        },
        "analysisPeriod": {
          "type": "integer",
          "description": "(Optional) The number of ms spent analyzing the call. The range is 1000 to 10000, default is 1000.",
          "example": 1000
        },
        "minimumValidSpeech": {
          "type": "integer",
          "description": "(Optional) The minimum number of ms of voice required to classify a call as voice detected. The range is from 50 to 500, default is 112.",
          "example": 112
        },
        "maxTimeAnalysis": {
          "type": "integer",
          "description": "(Optional) The maximum number of ms allowed for analysis before identifying a problem as dead air. The range is from 1000 to 10000, default is 3000.",
          "example": 3000
        },
        "maxTermToneAnalysis": {
          "type": "integer",
          "description": "(Optional) The maximum number of ms the dialer analyzes an answering machine voice message looking for a termination tone. The range is 1000 to 60000, default is 30000.",
          "example": 30000
        },
        "terminatingToneDetect": {
          "type": "boolean",
          "description": "(Optional) Determines if CPA should wait for the terminating tone of a voicemail before concluding. amdEnabled must be true when terminatingToneDetect is set to true, default is false.",
          "example": true
        }
      },
      "$$ref": "#/components/schemas/CallProgressAnalysisParamsRequest"
    },
    "ivrPorts": {
      "type": "integer",
      "description": "The number of IVR ports to use for this campaign. IVR ports are in use when calling a customer until the call is either ended or transferred to an agent. One IVR port can be considered equivalent to an agent in an agent based campaign.The range is from 1 to 1000.",
      "example": 10
    },
    "previewOfferTimeout": {
      "type": "integer",
      "description": "(Required if previewOfferTimeoutAutoAction is provided, optional otherwise) The number of seconds dialer waits for an agent to act on a preview campaign record, before performing the provided previewOfferTimeoutAutoAction. The range is from 0 to 7200(2 hours) for ACCEPT auto-action and 10 to 7200(2 hours) for other auto-actions. The default is 600(10 minutes).",
      "example": 300
    },
    "previewOfferTimeoutAutoAction": {
      "type": "string",
      "description": "(Required if previewOfferTimeout is provided, optional otherwise) The automatic action to be performed after the previewOfferTimeout duration has elapsed, if agent takes no action on the preview campaign record offered. Should be one of \"ACCEPT\", \"SKIP\", \"REMOVE\". The default is \"SKIP\".",
      "example": "ACCEPT"
    },
    "previewActionsDisabled": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "(Optional) The list of preview actions to be disabled for the agent when a preview campaign record is offered. Can be empty if no action should be disabled, otherwise should be one of \"SKIP\", \"REMOVE\" or both. The default is an empty list",
      "example": [
        "SKIP",
        "REMOVE"
      ]
    },
    "validCampaignTimes": {
      "type": "object",
      "description": "(Optional) Defines the valid operating hours for the campaign based on a weekly schedule and optional date-specific overrides. The campaign will only be active during the specified time windows.",
      "required": [
        "timeZone",
        "weeklySchedule"
      ],
      "properties": {
        "timeZone": {
          "type": "string",
          "description": "The IANA timezone name (e.g., 'America/New_York') that defines the timezone for all shift times in the schedule. This timezone is used to interpret the start and end times in the weekly schedule and date overrides.",
          "example": "America/New_York"
        },
        "weeklySchedule": {
          "type": "object",
          "required": [
            "monday",
            "tuesday",
            "wednesday",
            "thursday",
            "friday",
            "saturday",
            "sunday"
          ],
          "properties": {
            "monday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Monday. Can be empty if no shifts are scheduled."
            },
            "tuesday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Tuesday. Can be empty if no shifts are scheduled."
            },
            "wednesday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Wednesday. Can be empty if no shifts are scheduled."
            },
            "thursday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Thursday. Can be empty if no shifts are scheduled."
            },
            "friday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Friday. Can be empty if no shifts are scheduled."
            },
            "saturday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Saturday. Can be empty if no shifts are scheduled."
            },
            "sunday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Sunday. Can be empty if no shifts are scheduled."
            }
          },
          "description": "The recurring weekly schedule that defines when the campaign should be active. Each day of the week can have multiple shift time ranges."
        },
        "dateOverrides": {
          "type": "array",
          "items": {
            "type": "object",
            "required": [
              "date",
              "shiftTimes"
            ],
            "properties": {
              "date": {
                "type": "string",
                "pattern": "^\\d{4}-\\d{2}-\\d{2}$",
                "description": "The specific date for which the shift schedule should be overridden, in YYYY-MM-DD format.",
                "example": "2025-08-15"
              },
              "shiftTimes": {
                "type": "array",
                "items": {
                  "type": "object",
                  "required": [
                    "start",
                    "end"
                  ],
                  "properties": {
                    "start": {
                      "type": "string",
                      "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                      "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                      "example": "09:00"
                    },
                    "end": {
                      "type": "string",
                      "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                      "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                      "example": "17:00"
                    }
                  },
                  "$$ref": "#/components/schemas/ShiftTime"
                },
                "minItems": 0,
                "description": "The list of shift times that apply on this specific date, overriding the weekly schedule. An empty array indicates no shifts are scheduled for this date (e.g., holidays, company closures)."
              }
            },
            "$$ref": "#/components/schemas/DateOverride"
          },
          "description": "Optional list of date-specific schedule overrides that take precedence over the weekly schedule for particular dates (e.g., holidays, special events)."
        }
      },
      "example": {
        "timeZone": "America/New_York",
        "weeklySchedule": {
          "monday": [
            {
              "start": "09:00",
              "end": "13:00"
            },
            {
              "start": "14:00",
              "end": "18:00"
            }
          ],
          "tuesday": [
            {
              "start": "09:00",
              "end": "17:00"
            }
          ],
          "wednesday": [
            {
              "start": "10:00",
              "end": "14:00"
            }
          ],
          "thursday": [
            {
              "start": "09:00",
              "end": "13:00"
            },
            {
              "start": "14:00",
              "end": "18:00"
            }
          ],
          "friday": [
            {
              "start": "09:00",
              "end": "12:00"
            }
          ],
          "saturday": [
            {
              "start": "10:00",
              "end": "15:00"
            }
          ],
          "sunday": []
        },
        "dateOverrides": [
          {
            "date": "2025-08-15",
            "shiftTimes": [
              {
                "start": "11:00",
                "end": "16:00"
              }
            ]
          }
        ]
      },
      "$$ref": "#/components/schemas/ValidCampaignTimes"
    }
  },
  "$$ref": "#/components/schemas/StartCampaignRequest"
}
```

#### Responses

- **`202`** — The campaign was started for processing.
  ```json
  {
    "properties": {
      "data": {
        "items": {
          "properties": {
            "location": {
              "description": "Returns the url for performing subsequent campaign updates or campaign stop",
              "example": "https://api.wxcc-<dc>.cisco.com/v1/dialer/campaign/<campaignId>",
              "format": "url",
              "type": "string"
            }
          },
          "required": [
            "location"
          ],
          "type": "object",
          "$$ref": "#/components/schemas/CampaignURLResponse"
        },
        "type": "string"
      },
      "meta": {
        "properties": {
          "orgId": {
            "description": "Organization ID used for this operation.",
            "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101",
            "format": "uuid",
            "type": "string"
          }
        },
        "type": "object",
        "$$ref": "#/components/schemas/MetaSubInfo"
      }
    },
    "required": [
      "data",
      "meta"
    ],
    "type": "object",
    "$$ref": "#/components/schemas/CampaignListResponse"
  }
  ```
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 1.3 Campaign Manager: Stop Campaign Request

**Endpoint:** `DELETE /v1/dialer/campaign/{campaignId}`

The stop campaign API enables businesses to automate the process of managing outbound campaigns and integrate campaign deletion into their existing workflows or applications. Requires 'cjp.config_write' scope and one of the following roles: 'cjp.admin','id_full_admin','atlas-portal.partner.salesadmin','atlas-portal.partner.provision_admin' for authorization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignId` | `path` | `string` | Yes | The unique request id of the campaign that needs to be stopped |

#### Responses

- **`204`** — The campaign was stopped.
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 1.4 Campaign Manager: Update Campaign Request

**Endpoint:** `PUT /v1/dialer/campaign/{campaignId}`

By using an update campaign API, businesses can automate the process of modifying and managing outbound campaigns, and integrate campaign updates into their existing workflows or applications. This can help to improve efficiency and reduce errors, as well as allow for greater flexibility and control over outbound campaigns. Requires 'cjp.config_write' scope and one of the following roles: 'cjp.admin','id_full_admin','atlas-portal.partner.salesadmin','atlas-portal.partner.provision_admin' for authorization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignId` | `path` | `string` | Yes | The unique request id of the campaign that needs to be updated |

#### Request Body Schema

```json
{
  "required": [
    "dialingRate",
    "dialingListFetchURL",
    "outdialANI"
  ],
  "type": "object",
  "properties": {
    "dialingRate": {
      "type": "number",
      "format": "float",
      "description": "Number of contacts to be dialed out per available Agent. For Progressive 1:1 Dialer, it will support for only 1 contact and for Progressive 1:N Dialer it can support upto 10 contacts to be dialed out per available Agent",
      "example": 1
    },
    "campaignName": {
      "type": "string",
      "description": "(Optional) Used if different than id, maximum length 64 characters.",
      "example": "campaign1"
    },
    "authToken": {
      "type": "string",
      "description": "(Not in use) The token needed by the dialer for querying records.",
      "example": "Bearer <AuthToken>"
    },
    "dialingListFetchURL": {
      "type": "string",
      "description": "URL the dialer will use to fetch the list of contacts to dial for the campaign from campaign manager, maximum length 1024 characters.",
      "example": "campaignMgr/v1/<campaignId>/dialinglist/"
    },
    "outdialANI": {
      "type": "string",
      "description": "The ANI (E164)  that will be presented to the customer. These must be restricted to the configured outdial Eps in Webex Contact Center, maximum length 50 characters.",
      "example": "9784330011"
    },
    "noAnswerRingLimit": {
      "type": "integer",
      "description": "(Optional) Number of seconds before a dialed call from the dialer is considered not answered. The range is from 16 to 80, default is 32. This field is not applicable for Direct preview campaigns.",
      "example": 32
    },
    "maxDialingRate": {
      "type": "number",
      "format": "float",
      "description": "Caps the maximum dialing rate per agent at this value. The range is from 1.0 to 10.0, default is 1.0.",
      "example": 10
    },
    "reservationPercentage": {
      "type": "integer",
      "description": "(Not in use) The percentage of agents to reserve within the queue associated with the campaign. The range is from 0 to 100 , default is 100.",
      "example": 50
    },
    "previewOfferTimeout": {
      "type": "integer",
      "description": "(Required only if previewOfferTimeoutAutoAction is provided) The number of seconds dialer waits for an agent to act on a preview campaign record, before performing the provided previewOfferTimeoutAutoAction. The range is from 0 to 7200 seconds(2 hours) for ACCEPT auto-action, and from 10 to 7200 seconds(2 hours) for other auto-actions. The default value is 600 seconds(10 minutes).",
      "example": 300
    },
    "previewOfferTimeoutAutoAction": {
      "type": "string",
      "description": "(Required only if previewOfferTimeout is provided) The automatic action to be performed after the previewOfferTimeout duration has elapsed, if agent takes no action on the preview campaign record offered. The action can be \"ACCEPT\", \"SKIP\" or \"REMOVE\". The default action is \"SKIP\".",
      "example": "ACCEPT"
    },
    "previewActionsDisabled": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "(Optional) The list of preview actions to be disabled for the agent when a preview campaign record is offered. The list can be empty if no action should be disabled, otherwise it can be either \"SKIP\" or \"REMOVE\" or both. The default is an empty list",
      "example": [
        "SKIP",
        "REMOVE"
      ]
    },
    "validCampaignTimes": {
      "type": "object",
      "description": "(Optional) Defines the valid operating hours for the campaign based on a weekly schedule and optional date-specific overrides. The campaign will only be active during the specified time windows.",
      "required": [
        "timeZone",
        "weeklySchedule"
      ],
      "properties": {
        "timeZone": {
          "type": "string",
          "description": "The IANA timezone name (e.g., 'America/New_York') that defines the timezone for all shift times in the schedule. This timezone is used to interpret the start and end times in the weekly schedule and date overrides.",
          "example": "America/New_York"
        },
        "weeklySchedule": {
          "type": "object",
          "required": [
            "monday",
            "tuesday",
            "wednesday",
            "thursday",
            "friday",
            "saturday",
            "sunday"
          ],
          "properties": {
            "monday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Monday. Can be empty if no shifts are scheduled."
            },
            "tuesday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Tuesday. Can be empty if no shifts are scheduled."
            },
            "wednesday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Wednesday. Can be empty if no shifts are scheduled."
            },
            "thursday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Thursday. Can be empty if no shifts are scheduled."
            },
            "friday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Friday. Can be empty if no shifts are scheduled."
            },
            "saturday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Saturday. Can be empty if no shifts are scheduled."
            },
            "sunday": {
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "start",
                  "end"
                ],
                "properties": {
                  "start": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                    "example": "09:00"
                  },
                  "end": {
                    "type": "string",
                    "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                    "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                    "example": "17:00"
                  }
                },
                "$$ref": "#/components/schemas/ShiftTime"
              },
              "description": "List of shift times for Sunday. Can be empty if no shifts are scheduled."
            }
          },
          "description": "The recurring weekly schedule that defines when the campaign should be active. Each day of the week can have multiple shift time ranges."
        },
        "dateOverrides": {
          "type": "array",
          "items": {
            "type": "object",
            "required": [
              "date",
              "shiftTimes"
            ],
            "properties": {
              "date": {
                "type": "string",
                "pattern": "^\\d{4}-\\d{2}-\\d{2}$",
                "description": "The specific date for which the shift schedule should be overridden, in YYYY-MM-DD format.",
                "example": "2025-08-15"
              },
              "shiftTimes": {
                "type": "array",
                "items": {
                  "type": "object",
                  "required": [
                    "start",
                    "end"
                  ],
                  "properties": {
                    "start": {
                      "type": "string",
                      "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                      "description": "The start time of the shift in 24-hour format (HH:MM). Must be earlier than the end time.",
                      "example": "09:00"
                    },
                    "end": {
                      "type": "string",
                      "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
                      "description": "The end time of the shift in 24-hour format (HH:MM). Must be later than the start time.",
                      "example": "17:00"
                    }
                  },
                  "$$ref": "#/components/schemas/ShiftTime"
                },
                "minItems": 0,
                "description": "The list of shift times that apply on this specific date, overriding the weekly schedule. An empty array indicates no shifts are scheduled for this date (e.g., holidays, company closures)."
              }
            },
            "$$ref": "#/components/schemas/DateOverride"
          },
          "description": "Optional list of date-specific schedule overrides that take precedence over the weekly schedule for particular dates (e.g., holidays, special events)."
        }
      },
      "example": {
        "timeZone": "America/New_York",
        "weeklySchedule": {
          "monday": [
            {
              "start": "09:00",
              "end": "13:00"
            },
            {
              "start": "14:00",
              "end": "18:00"
            }
          ],
          "tuesday": [
            {
              "start": "09:00",
              "end": "17:00"
            }
          ],
          "wednesday": [
            {
              "start": "10:00",
              "end": "14:00"
            }
          ],
          "thursday": [
            {
              "start": "09:00",
              "end": "13:00"
            },
            {
              "start": "14:00",
              "end": "18:00"
            }
          ],
          "friday": [
            {
              "start": "09:00",
              "end": "12:00"
            }
          ],
          "saturday": [
            {
              "start": "10:00",
              "end": "15:00"
            }
          ],
          "sunday": []
        },
        "dateOverrides": [
          {
            "date": "2025-08-15",
            "shiftTimes": [
              {
                "start": "11:00",
                "end": "16:00"
              }
            ]
          }
        ]
      },
      "$$ref": "#/components/schemas/ValidCampaignTimes"
    }
  },
  "$$ref": "#/components/schemas/UpdateCampaignRequest"
}
```

#### Responses

- **`202`** — The campaign was updated successfully
  ```json
  {
    "properties": {
      "data": {
        "items": {
          "properties": {
            "location": {
              "description": "Returns the url for performing subsequent campaign updates or campaign stop",
              "example": "https://api.wxcc-<dc>.cisco.com/v1/dialer/campaign/<campaignId>",
              "format": "url",
              "type": "string"
            }
          },
          "required": [
            "location"
          ],
          "type": "object",
          "$$ref": "#/components/schemas/CampaignURLResponse"
        },
        "type": "string"
      },
      "meta": {
        "properties": {
          "orgId": {
            "description": "Organization ID used for this operation.",
            "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101",
            "format": "uuid",
            "type": "string"
          }
        },
        "type": "object",
        "$$ref": "#/components/schemas/MetaSubInfo"
      }
    },
    "required": [
      "data",
      "meta"
    ],
    "type": "object",
    "$$ref": "#/components/schemas/CampaignListResponse"
  }
  ```
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

## 2. Media And Routing: Captures

### 2.1 Captures: List Captures

**Endpoint:** `POST /v1/captures/query`

Retrieve a list of Captures given a set of task IDs.

### Captures Availability

Not all tasks will have captures by default and they will be available based on the organization's configurations and retention policy. Querying closed tasks is recommended, as open tasks may return incomplete data.

Transcripts retrieved through this API are post-interaction artifacts.
- For voice transcripts are available when at least one transcript based configuration/feature is enabled such as Auto CSAT, Agent Well Being, Call Drop Summary, Topics Analytics, Real Time Transcription etc. Please refer the [guide to get started with the transcripts](/docs/guide-for-contact-center-transcripts).

- For digital channels such as Chat, Email, Social, Work Item, and Custom Messaging, transcripts are generated from the conversation messages. Please refer [guide for digital transcripts](/docs/guide-for-digital-transcripts) for more details

### URL Expiry

The maximum duration of validity of pre signed URL or default value when no value is passed for urlExpiration is 60 minutes.

### Authentication & Authorization

This API requires a valid bearer token. The caller must satisfy the scope and role requirements for one of the following:

#### Service App
- **Required Scope:** `cjp:config_read`
- The `orgId` must be provided in the request body and must match the token's org.
- For service app setup, refer to [Contact Center Service Apps](/docs/contact-center-service-apps).

#### Org Admin
- **Required Scopes:** `Identity:SCIM` and `Identity:Organization`
- **Required Role (one of):** `id_full_admin`, `id_readonly_admin`, `cjp.admin`, or `atlas-portal.partner.provision_admin`
- The user must belong to the organization being queried. If `orgId` is provided in the request body, it must match the token's org. If `orgId` is omitted, it is inferred from the token.

#### Partner Admin
- **Required Scope:** `Identity:SCIM` for the managed org
- **Required Role:** `atlas-portal.partner.salesadmin`
- The org ID must be included in the managed org list. This is accomplished by adding the org to the `Managed customer orgs` list in control hub.

#### Supervisor
- **Required Role:** `cjp.supervisor`
- The user must belong to the organization being queried. If `orgId` is provided in the request body, it must match the token's org. If `orgId` is omitted, it is inferred from the token.

**Note:** Please refer to the contact center setup documentation for the configuration details.

#### Request Body Schema

```json
{
  "required": [
    "query"
  ],
  "type": "object",
  "properties": {
    "query": {
      "required": [
        "taskIds"
      ],
      "type": "object",
      "properties": {
        "orgId": {
          "type": "string",
          "description": "Organization ID to use for this operation. If unspecified, inferred from token. Token must have permission to interact with this organization.",
          "example": "8e18afdf-db79-449b-b4f5-ee4f14d9f45e"
        },
        "urlExpiration": {
          "maximum": 60,
          "type": "integer",
          "description": "Expiration time of returned s3 url (in minutes).",
          "format": "int32",
          "example": 30
        },
        "taskIds": {
          "maxItems": 10,
          "uniqueItems": true,
          "type": "array",
          "description": "Comma separated list of taskIds to gather captures for. Maximum number of taskIds allowed are 10",
          "example": [
            "8e18afdf-db79-449b-b4f5-ee4f14d9f45e"
          ],
          "items": {
            "type": "string",
            "format": "uuid"
          }
        },
        "includeSegments": {
          "type": "boolean",
          "description": "Flag; (true) for individual capture segments of main recording, (false) for a stitched capture.",
          "example": true
        },
        "includeVARecordings": {
          "type": "boolean",
          "description": "Flag; (true) for including virtual agent (VA) recordings, (false) for excluding virtual agent recordings. The default value is false.",
          "example": false
        },
        "includeScreenRecordings": {
          "type": "boolean",
          "description": "Flag; (true) will return screen recording if available else will return empty array, (false) will exclude screen recordings. The default value is false.",
          "example": false
        },
        "includeAllDigitalVersions": {
          "type": "boolean",
          "description": "Flag; (true) returns all available digital transcript artifacts for each requested task, including both legacy and schema-versioned digital transcript artifacts when both exist. (false) or omitted returns the default Captures behavior. This field applies only to digital transcript artifacts and does not change recording or voice transcript retrieval.",
          "example": true
        }
      },
      "$$ref": "#/components/schemas/RecordingQuery"
    }
  },
  "$$ref": "#/components/schemas/RecordingBodyParams"
}
```

#### Responses

- **`200`** — Returns Recording and Transcription details. If a provided taskId is not found for the specified organization, the API will return a 200 OK response with empty recording and transcription fields for that task.
This behavior is intentional to allow partial results when multiple taskIds are provided; unmatched taskIds do not result in a 4xx error.
  ```json
  {
    "required": [
      "data",
      "meta"
    ],
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "orgId": {
            "type": "string",
            "description": "Organization ID used for this operation.",
            "format": "uuid",
            "example": "f1b130da-0cad-4d8b-91dd-7a3085440e89"
          },
          "urlExpiration": {
            "type": "integer",
            "description": "Number of minutes (from now) when the signed url expires.",
            "format": "int32",
            "example": 30
          }
        },
        "$$ref": "#/components/schemas/RecordingMetaData"
      },
      "data": {
        "type": "array",
        "items": {
          "required": [
            "recording",
            "transcription"
          ],
          "type": "object",
          "properties": {
            "taskId": {
              "type": "string",
              "description": "The ID of the task.",
              "format": "uuid",
              "example": "e890a591-63f0-4984-a8f2-00e631368fb4"
            },
            "recording": {
              "type": "array",
              "items": {
                "required": [
                  "attributes"
                ],
                "type": "object",
                "properties": {
                  "id": {
                    "type": "string",
                    "description": "The ID of the recording.",
                    "example": "f1b130da-0cad-4d8b-91dd-7a3085440e89"
                  },
                  "segment": {
                    "type": "boolean",
                    "description": "Flag; Indicates if this is the entire recording or only a segment of main recording. This flag will be always false for consult callType.",
                    "example": true
                  },
                  "attributes": {
                    "type": "object",
                    "properties": {
                      "fileName": {
                        "type": "string",
                        "description": "The file name of the recording.",
                        "example": "recording-1.wav"
                      },
                      "filePath": {
                        "type": "string",
                        "description": "Capture download url.",
                        "example": "https://cjp-ccone-devus1-media-storage-recording.s3.amazonaws.com/9e4895c9-787b-4615-b15f-f1b3b12c3091/"
                      },
                      "startTime": {
                        "type": "integer",
                        "description": "Begin time of capture(epoch timestamp)",
                        "format": "int64",
                        "example": 1617373126000
                      },
                      "stopTime": {
                        "type": "integer",
                        "description": "End time of capture(epoch timestamp).",
                        "format": "int64",
                        "example": 1627373126000
                      },
                      "participants": {
                        "type": "array",
                        "description": "Comma separated list of CI user Id (UUID) of agents, masked customer contact email/phone details and virtual agent id if any involved in the recording.",
                        "example": [
                          "e890a591-63f0-4984-a8f2-00e631368fb4",
                          "+121****1219"
                        ],
                        "items": {
                          "type": "string"
                        }
                      },
                      "channel1": {
                        "type": "string",
                        "description": "Caller - channel contains caller audio only, Agent - channel contains agent audio only for main call and its segments, VA - channel contains virtual agent audio only.",
                        "example": "Caller|Agent|VA"
                      },
                      "channel2": {
                        "type": "string",
                        "description": "Agent if callType is consult. For main callType, Agent/Caller/VA/Others based on number of participants.",
                        "example": "Caller|Agent|VA|Others"
                      },
                      "callType": {
                        "type": "string",
                        "description": "main if recording belongs to main call; consult if recording belongs to consult call; va-main if recording belongs to virtual agent in main call; va-consult if recording belongs to virtual agent in consult call.",
                        "example": "main|consult|va-main|va-consult"
                      },
                      "sensitive": {
                        "type": "boolean",
                        "description": "Applicable only to virtual agent recordings. Flag; (true) indicates the virtual agent recording may contain sensitive information, (false) otherwise.",
                        "example": true
                      }
                    },
                    "$$ref": "#/components/schemas/RecordingAttributes"
                  }
                },
                "$$ref": "#/components/schemas/RecordingMulti"
              }
            },
            "transcription": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "source": {
                    "type": "string",
                    "description": "Source of the transcription",
                    "example": "recording|realtime-voice|chat|sms|{{ <WorkItem> channel name }}|{{ <CustomMessaging> channel name }} etc."
                  },
                  "provider": {
                    "type": "string",
                    "description": "Provider of the generated transcription",
                    "example": "CISCO|CCAI"
                  },
                  "id": {
                    "type": "string",
                    "description": "Voice Channel Transcript: Ccai ConfigId, Digital Channel Transcript: Conversation Id",
                    "example": "cfg-id-101|CSRKT4K37D9OM2567"
                  },
                  "fileName": {
                    "type": "string",
                    "description": "The file name of the transcript.",
                    "example": "voiceTranscript.json|emailTranscript.json|facebookTranscript.json etc."
                  },
                  "filePath": {
                    "type": "string",
                    "description": "Capture download url",
                    "example": "https://cjp-ccone-devus1-media-storage-recording.s3.amazonaws.com/9e4895c9-787b-4615-b15f-f1b3b12c3091/"
                  },
                  "startTime": {
                    "type": "string",
                    "description": "Begin time of capture(epoch timestamp)",
                    "example": "1617373126000"
                  },
                  "languageCode": {
                    "type": "string",
                    "description": "Language of the transcript",
                    "example": "en-US"
                  },
                  "createTime": {
                    "type": "string",
                    "description": "Create time of capture(epoch timestamp)",
                    "example": "1617373126000"
                  },
                  "transcriptSchemaVersion": {
                    "type": "string",
                    "description": "Indicates the version of the transcript schema being used. This field specifies whether the transcript data conforms to the old format or the new VCON format, enabling the system to correctly interpret and process the transcript payload. For more details, see the [migration guide](/docs/migrating-to-cc-vcon-transcripts).",
                    "example": "vcon-01|vcon-04"
                  }
                },
                "$$ref": "#/components/schemas/TranscriptMulti"
              }
            },
            "screenRecordings": {
              "type": "array",
              "items": {
                "required": [
                  "id",
                  "attributes"
                ],
                "type": "object",
                "properties": {
                  "id": {
                    "type": "string",
                    "description": "The ID of the screen recording.",
                    "example": "f13b9c64-0d72-4e8a-b5f1-9a6d3c2e7b15"
                  },
                  "attributes": {
                    "required": [
                      "fileName",
                      "filePath",
                      "startTime",
                      "stopTime",
                      "agentId",
                      "screenId"
                    ],
                    "type": "object",
                    "properties": {
                      "fileName": {
                        "type": "string",
                        "description": "The file name of the screen recording.",
                        "example": "3305322a-630c-4791-a068-4a751529c4d7-segment.wav"
                      },
                      "filePath": {
                        "type": "string",
                        "description": "Screen recording download URL.",
                        "example": "https://cjp-ccone-intgus1-media-storage-recording.s3.amazonaws.com/470c589d-ce3f-4afe-adec-575c73c0e472"
                      },
                      "startTime": {
                        "type": "integer",
                        "description": "Begin time of screen recording (epoch timestamp)",
                        "format": "int64",
                        "example": 1617373126000
                      },
                      "stopTime": {
                        "type": "integer",
                        "description": "End time of screen recording (epoch timestamp).",
                        "format": "int64",
                        "example": 1627373126000
                      },
                      "agentId": {
                        "type": "string",
                        "description": "The ID of the agent whose screen was recorded.",
                        "example": "e890a591-63f0-4984-a8f2-00e631368fb4"
                      },
                      "screenId": {
                        "type": "string",
                        "description": "The ID of the screen being recorded.",
                        "example": "2e8f4a19-7b35-4c6d-93a1-d5f0b7c2e855"
                      }
                    },
                    "$$ref": "#/components/schemas/ScreenRecordingAttributes"
                  }
                },
                "$$ref": "#/components/schemas/ScreenRecordingMulti"
              }
            }
          },
          "$$ref": "#/components/schemas/MultipleInteractionsRecording"
        }
      }
    },
    "$$ref": "#/components/schemas/DownloadMultipleInteractionsResponse"
  }
  ```
- **`400`** — Error: urlExpiration should be greater than 0.
- **`401`** — Unauthorized, token is invalid
- **`403`** — Forbidden From Accessing Resources
- **`404`** — Not Found
- **`429`** — Too many requests have been sent in a given amount of time and the request has been rate limited
- **`500`** — An Unexpected Error Occurred

---
