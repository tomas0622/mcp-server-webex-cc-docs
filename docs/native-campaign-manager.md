# Webex Contact Center: Native Campaign Manager Documentation & Schema Reference

This document is an automated structured reference of all API endpoints under **Webex Contact Center: Native Campaign Manager**, including OpenAPI specifications, HTTP methods, paths, parameters, request body schemas, and response schemas.

## Table of Contents

- [1. Native Campaign Manager: Campaigns](#1-native-campaign-manager--campaigns)
- [2. Native Campaign Manager: Contact Lists](#2-native-campaign-manager--contact-lists)
- [3. Native Campaign Manager: DNC Lists](#3-native-campaign-manager--dnc-lists)

---

## 1. Native Campaign Manager: Campaigns

### 1.1 Campaigns: List Campaigns by Campaign Group

**Endpoint:** `GET /v3/campaign-management/campaign-groups/{campaignGroupName}/campaigns`

Retrieves the list of campaigns that belong to the specified campaign group. Results are paginated and can optionally be filtered by campaign status.

**Note:** The `campaignStatus` filter is case-insensitive. Allowed values are `Draft`, `Running`, `Pending`, `Paused`, `Completed`, `Ended`. Unknown values will result in a 400 response.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignGroupName` | `path` | `string` | Yes | The name of the campaign group whose campaigns are to be retrieved. Case-insensitive matching.   **Allowed characters:** - `A-Z`, `a-z`, `0-9`, `_` (underscore), space  **Allowed Length** `1..64` |
| `page` | `query` | `integer` | No | The page number of the result set to retrieve (1-based). |
| `pageSize` | `query` | `integer` | No | The number of campaigns to return per page. Must be between 1 and 100. |
| `campaignStatus` | `query` | `string` | No | Optional filter for campaign status. Case-insensitive. Allowed values: `Draft`, `Running`, `Pending`, `Paused`, `Completed`, `Ended`. |

#### Responses

- **`200`** — Campaigns successfully retrieved for the specified campaign group.
  ```json
  {
    "type": "object",
    "description": "Response payload for retrieving campaigns within a campaign group, including pagination metadata.",
    "required": [
      "outcome",
      "statusCode",
      "campaigns",
      "pagination"
    ],
    "example": {
      "outcome": "Success",
      "statusCode": 0,
      "campaigns": [
        {
          "campaignId": "CCV_1780403367475",
          "campaignName": "Auto_Loan_Collection Campaigns",
          "campaignGroupName": "Debt_Collection Campaigns",
          "channel": "Voice",
          "campaignType": "Basic",
          "campaignDialingMode": "StandardPreview",
          "status": "Running",
          "createdTime": "2026-06-02T07:59:27Z",
          "lastUpdatedTime": "2026-06-02T07:57:58Z",
          "startDate": "2026-06-01",
          "endDate": "2026-12-31",
          "campaignCreatedBy": "John Smith",
          "controlHubChannelEntryPointID": "a62231af-866b-404c-bc74-b8db98b76e6c",
          "outdialANI": "+1512345678",
          "cpaEnabled": "Yes",
          "numberOfSFTPContactLists": 0,
          "numberOfAPIContactLists": 10,
          "numberOfManualFileContactLists": 2
        }
      ],
      "pagination": {
        "page": 1,
        "pageSize": 10,
        "totalCount": 50,
        "totalPages": 5
      }
    },
    "properties": {
      "outcome": {
        "type": "string",
        "description": "High-level outcome of the request.",
        "example": "Success"
      },
      "statusCode": {
        "type": "integer",
        "description": "Application-level status code. `0` indicates success.",
        "example": 0
      },
      "campaigns": {
        "type": "array",
        "description": "List of campaigns belonging to the campaign group for the requested page.",
        "items": {
          "type": "object",
          "description": "Basic information for a campaign within a campaign group.",
          "properties": {
            "campaignId": {
              "type": "string",
              "description": "Unique identifier of the campaign.",
              "example": "CCV_1779692613096"
            },
            "campaignName": {
              "type": "string",
              "description": "Display name of the campaign.",
              "example": "Auto_Loan_Collection Campaigns"
            },
            "campaignGroupName": {
              "type": "string",
              "description": "Name of the campaign group to which the campaign belongs.",
              "example": "Debt_Collection Campaigns"
            },
            "channel": {
              "type": "string",
              "description": "Channel through which the campaign is executed.",
              "example": "CCVOICE"
            },
            "campaignType": {
              "type": "string",
              "description": "Type of campaign configuration.",
              "enum": [
                "Basic",
                "Advanced"
              ],
              "example": "Basic"
            },
            "campaignDialingMode": {
              "type": "string",
              "description": "Dialing mode of the campaign.",
              "enum": [
                "Progressive",
                "Predictive",
                "ProgressiveIvr",
                "PredictiveIvr",
                "StandardPreview",
                "DirectPreview"
              ],
              "example": "StandardPreview"
            },
            "status": {
              "type": "string",
              "description": "Current status of the campaign.",
              "enum": [
                "Draft",
                "Running",
                "Pending",
                "Paused",
                "Completed",
                "Ended"
              ],
              "example": "Running"
            },
            "createdTime": {
              "type": "string",
              "format": "date-time",
              "description": "Timestamp when the campaign was created (ISO 8601, UTC).",
              "example": "2026-05-25T02:33:33Z"
            },
            "lastUpdatedTime": {
              "type": "string",
              "description": "Timestamp when the campaign was last updated (ISO 8601, UTC).",
              "example": "2026-05-25T02:35:30Z"
            },
            "startDate": {
              "type": "string",
              "description": "Campaign schedule start date in `yyyy-MM-dd` format.",
              "example": "2026-06-01"
            },
            "endDate": {
              "type": "string",
              "description": "Campaign schedule end date in `yyyy-MM-dd` format. Returns `N/A` when the campaign has no configured end date.",
              "example": "2026-12-31"
            },
            "sourceCampaigns": {
              "type": "array",
              "description": "List of source campaigns in chaining from where the contacts are derived. Omitted from the response when empty.",
              "items": {
                "type": "string"
              }
            },
            "fieldMapping": {
              "type": "string",
              "description": "Name of the field mapping associated with the campaign.",
              "example": "Auto_Loans_Field_Mapping"
            },
            "timezone": {
              "type": "string",
              "description": "Timezone configured for the campaign schedule.",
              "example": "UTC - 06:00 / USA / Central Time / Chicago, Dallas, Memphis, Nashville"
            },
            "scheduleType": {
              "type": "string",
              "description": "Type of schedule configured for the campaign. `Basic` uses a single daily start/end window; `Advanced` provides per-day windows with named day-of-week entries.",
              "enum": [
                "Basic",
                "Advanced"
              ],
              "example": "Advanced"
            },
            "scheduleInfo": {
              "type": "array",
              "nullable": true,
              "description": "Schedule windows for the campaign. The shape of each entry depends on `scheduleType`: for `Basic`, entries are simple `startTime`/`endTime` windows; for `Advanced`, entries describe a specific day-of-week with one or more time slots.",
              "items": {
                "oneOf": [
                  {
                    "type": "object",
                    "description": "Basic schedule slot with a single start and end time, applied to every day the campaign runs.",
                    "required": [
                      "startTime",
                      "endTime"
                    ],
                    "properties": {
                      "startTime": {
                        "type": "string",
                        "description": "Start time of the schedule slot in HH:mm (24-hour) format.",
                        "example": "02:00"
                      },
                      "endTime": {
                        "type": "string",
                        "description": "End time of the schedule slot in HH:mm (24-hour) format.",
                        "example": "06:00"
                      }
                    },
                    "$$ref": "#/components/schemas/ScheduleSlot"
                  },
                  {
                    "type": "object",
                    "description": "Advanced schedule entry describing one day of the week and its calling time slots.",
                    "required": [
                      "name",
                      "day",
                      "slots"
                    ],
                    "properties": {
                      "name": {
                        "type": "string",
                        "description": "Day-of-week name.",
                        "enum": [
                          "Sunday",
                          "Monday",
                          "Tuesday",
                          "Wednesday",
                          "Thursday",
                          "Friday",
                          "Saturday"
                        ],
                        "example": "Monday"
                      },
                      "day": {
                        "type": "string",
                        "description": "Day-of-week index as a string. `1` = Sunday through `7` = Saturday.",
                        "enum": [
                          "1",
                          "2",
                          "3",
                          "4",
                          "5",
                          "6",
                          "7"
                        ],
                        "example": "2"
                      },
                      "slots": {
                        "type": "array",
                        "description": "One or more start/end time slots active on this day.",
                        "items": {
                          "type": "object",
                          "description": "Basic schedule slot with a single start and end time, applied to every day the campaign runs.",
                          "required": [
                            "startTime",
                            "endTime"
                          ],
                          "properties": {
                            "startTime": {
                              "type": "string",
                              "description": "Start time of the schedule slot in HH:mm (24-hour) format.",
                              "example": "02:00"
                            },
                            "endTime": {
                              "type": "string",
                              "description": "End time of the schedule slot in HH:mm (24-hour) format.",
                              "example": "06:00"
                            }
                          },
                          "$$ref": "#/components/schemas/ScheduleSlot"
                        },
                        "example": [
                          {
                            "startTime": "08:00",
                            "endTime": "20:00"
                          }
                        ]
                      }
                    },
                    "$$ref": "#/components/schemas/AdvancedScheduleDay"
                  }
                ]
              }
            },
            "safeCallingWindow": {
              "type": "array",
              "description": "Safe-calling windows for the campaign.",
              "items": {
                "type": "object",
                "properties": {
                  "scwStartTime": {
                    "type": "string",
                    "description": "Start time of the safe-calling window in HH:mm (24-hour) format.",
                    "example": "08:00"
                  },
                  "scwEndTime": {
                    "type": "string",
                    "description": "End time of the safe-calling window in HH:mm (24-hour) format.",
                    "example": "20:00"
                  }
                },
                "$$ref": "#/components/schemas/SafeCallingWindow"
              }
            },
            "contactAttemptsStrategy": {
              "type": "object",
              "description": "Strategy that governs how many times and in what order contacts are attempted. May be null if not configured.",
              "properties": {
                "maxAttempts": {
                  "type": "array",
                  "description": "Maximum attempts for the interval.",
                  "items": {
                    "type": "object",
                    "properties": {
                      "interval": {
                        "type": "string",
                        "description": "Interval identifier (e.g., `CLE` for Campaign List Expiry, `1D` for one day).",
                        "example": "1D"
                      },
                      "maxCount": {
                        "type": "string",
                        "description": "Maximum number of attempts allowed in the interval.",
                        "example": "4"
                      }
                    },
                    "$$ref": "#/components/schemas/MaxAttemptRule"
                  }
                },
                "contactModesPriority": {
                  "type": "array",
                  "description": "Ordered priority of contact modes.",
                  "items": {
                    "type": "object",
                    "properties": {
                      "mode": {
                        "type": "string",
                        "description": "Display name of the contact mode (e.g., `Home`, `Office`).",
                        "example": "Home"
                      },
                      "priority": {
                        "type": "integer",
                        "description": "Priority order for the contact mode (lower is higher priority).",
                        "example": 1
                      },
                      "maxCount": {
                        "type": "integer",
                        "nullable": true,
                        "description": "Maximum count for this contact mode."
                      }
                    },
                    "$$ref": "#/components/schemas/ContactModePriority"
                  }
                },
                "sequentialDialing": {
                  "type": "object",
                  "description": "Sequential dialing configuration for the campaign.",
                  "properties": {
                    "enabled": {
                      "type": "integer",
                      "description": "Whether sequential dialing is enabled. `1` for enabled, `0` for disabled.",
                      "enum": [
                        0,
                        1
                      ],
                      "example": 1
                    },
                    "noOfCycles": {
                      "type": "integer",
                      "description": "Maximum number of dialing cycles.",
                      "example": 5
                    },
                    "cycleInterval": {
                      "type": "object",
                      "description": "Time between dialing cycles, expressed in days/hours/minutes.",
                      "properties": {
                        "days": {
                          "type": "integer",
                          "description": "Days component.",
                          "example": 0
                        },
                        "hours": {
                          "type": "integer",
                          "description": "Hours component.",
                          "example": 0
                        },
                        "minutes": {
                          "type": "integer",
                          "description": "Minutes component.",
                          "example": 30
                        }
                      },
                      "$$ref": "#/components/schemas/CycleInterval"
                    }
                  },
                  "$$ref": "#/components/schemas/SequentialDialing"
                },
                "wrapUpCodesSet": {
                  "type": "string",
                  "description": "Name of the wrap-up codes set applied to the campaign.",
                  "example": "Auto_Loans_WrapUpCodes_Set"
                },
                "telephonyOutcomeSet": {
                  "type": "string",
                  "description": "Name of the telephony outcome set applied to the campaign.",
                  "example": "Auto_Loans_TelephonyOutcomes_Set"
                }
              }
            },
            "contactFlowPriority": {
              "type": "object",
              "description": "Contact flow priority applied during dialing. Either a `Contact Attribute` priority or a `FreshVsRetry` priority.",
              "oneOf": [
                {
                  "type": "object",
                  "description": "Contact-attribute-based priority. Contacts are ordered by the values of the named attributes.",
                  "properties": {
                    "priorityBasedOn": {
                      "type": "string",
                      "description": "Discriminator value indicating attribute-based priority.",
                      "enum": [
                        "Contact Attribute"
                      ],
                      "example": "Contact Attribute"
                    },
                    "attributes": {
                      "type": "array",
                      "description": "Names of the contact attributes used for ordering.",
                      "items": {
                        "type": "string"
                      },
                      "example": [
                        "Outstanding_Balance"
                      ]
                    },
                    "orderBy": {
                      "type": "string",
                      "description": "Sort order applied to the attribute values.",
                      "enum": [
                        "Ascending",
                        "Descending"
                      ],
                      "example": "Descending"
                    }
                  },
                  "$$ref": "#/components/schemas/ContactAttributePriority"
                },
                {
                  "type": "object",
                  "description": "Fresh-versus-retry priority. Splits dialing capacity between brand-new contacts and retry attempts using the configured percentages and ordering.",
                  "properties": {
                    "priorityBasedOn": {
                      "type": "string",
                      "description": "Discriminator value indicating fresh-versus-retry priority.",
                      "enum": [
                        "FreshVsRetry"
                      ],
                      "example": "FreshVsRetry"
                    },
                    "retryPercentage": {
                      "type": "string",
                      "description": "Percentage of dialing capacity allocated to retry attempts. Combined with `freshPercentage` should equal 100.",
                      "example": "45"
                    },
                    "retryPriority": {
                      "type": "string",
                      "description": "Order in which retry contacts are picked.",
                      "enum": [
                        "FIFO",
                        "LIFO"
                      ],
                      "example": "LIFO"
                    },
                    "freshPercentage": {
                      "type": "string",
                      "description": "Percentage of dialing capacity allocated to fresh contacts. Combined with `retryPercentage` should equal 100.",
                      "example": "55"
                    },
                    "freshPriority": {
                      "type": "string",
                      "description": "Order in which fresh contacts are picked.",
                      "enum": [
                        "FIFO",
                        "LIFO"
                      ],
                      "example": "FIFO"
                    }
                  },
                  "$$ref": "#/components/schemas/FreshVsRetryPriority"
                }
              ],
              "example": {
                "priorityBasedOn": "Contact Attribute",
                "attributes": [
                  "Outstanding_Balance"
                ],
                "orderBy": "Descending"
              }
            },
            "campaignCreatedBy": {
              "type": "string",
              "description": "User or system that created the campaign.",
              "example": "John Smith"
            },
            "controlHubChannelEntryPointID": {
              "type": "string",
              "format": "uuid",
              "description": "Control Hub Channel (a.k.a. Entry Point) associated with the campaign.",
              "example": "a62231af-866b-404c-bc74-b8db98b76e6c"
            },
            "outdialANI": {
              "type": "string",
              "description": "ANI used for outdial in E.164 format.",
              "example": "+1512345678"
            },
            "dncLists": {
              "type": "array",
              "description": "DNC lists applied to the campaign.",
              "items": {
                "type": "string"
              },
              "example": [
                "Auto_Loans_DNC",
                "Debt_Collections_DNC"
              ]
            },
            "purposeTags": {
              "type": "array",
              "description": "Purpose tags applied to the campaign.",
              "items": {
                "type": "string"
              },
              "example": [
                "Debt_Collection",
                "AutoLoanCollection"
              ]
            },
            "pAndLTag": {
              "type": "string",
              "description": "P&L tag associated with the campaign.",
              "example": "Auto_Loans"
            },
            "cpaEnabled": {
              "type": "string",
              "description": "Whether Call Progress Analysis (CPA) is enabled for the campaign.",
              "enum": [
                "Yes",
                "No"
              ],
              "example": "Yes"
            },
            "numberOfSFTPContactLists": {
              "type": "integer",
              "description": "Number of SFTP-sourced contact lists associated with the campaign.",
              "example": 0
            },
            "numberOfAPIContactLists": {
              "type": "integer",
              "description": "Number of API-sourced contact lists associated with the campaign.",
              "example": 10
            },
            "numberOfManualFileContactLists": {
              "type": "integer",
              "description": "Number of manually uploaded file contact lists associated with the campaign.",
              "example": 2
            }
          },
          "$$ref": "#/components/schemas/CampaignBasicInfo"
        }
      },
      "pagination": {
        "type": "object",
        "description": "Pagination metadata for a paged response.",
        "required": [
          "page",
          "pageSize",
          "totalCount",
          "totalPages"
        ],
        "properties": {
          "page": {
            "type": "integer",
            "description": "Current page number (1-based).",
            "example": 1
          },
          "pageSize": {
            "type": "integer",
            "description": "Number of items returned per page.",
            "example": 20
          },
          "totalCount": {
            "type": "integer",
            "description": "Total number of campaigns matching the query.",
            "example": 14
          },
          "totalPages": {
            "type": "integer",
            "description": "Total number of pages available for the query.",
            "example": 1
          }
        },
        "$$ref": "#/components/schemas/PaginationInfo"
      }
    },
    "$$ref": "#/components/schemas/GetCampaignListResponse"
  }
  ```
- **`400`** — Bad Request: The request was invalid (e.g., invalid `page`, `pageSize`, or `campaignStatus`).
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "description": "Application error code for the bad request.",
        "example": 1001
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining what went wrong with the request.",
        "example": "Invalid pageSize. Allowed range is 1 to 100."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594b"
      }
    },
    "example": {
      "code": 1001,
      "message": "Invalid pageSize. Allowed range is 1 to 100.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594b"
    },
    "$$ref": "#/components/schemas/BadRequestError"
  }
  ```
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          401
        ],
        "description": "HTTP status code for Unauthorized.",
        "example": 401
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the authentication failure.",
        "example": "Invalid or expired access token."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f591"
      }
    },
    "example": {
      "code": 401,
      "message": "Invalid or expired access token.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f591"
    },
    "$$ref": "#/components/schemas/UnauthorizedError"
  }
  ```
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed. The feature may not be enabled for this organization or the user lacks required permissions.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          403
        ],
        "description": "HTTP status code for Forbidden.",
        "example": 403
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the authorization failure.",
        "example": "Feature is not enabled for this organization."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f592"
      }
    },
    "example": {
      "code": 403,
      "message": "Feature is not enabled for this organization.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f592"
    },
    "$$ref": "#/components/schemas/ForbiddenError"
  }
  ```
- **`404`** — Not Found: The specified campaign group does not exist.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "description": "Application error code indicating resource not found.",
        "example": 1004
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining what resource was not found.",
        "example": "Campaign group 'Carshield_25May2026' not found."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f593"
      }
    },
    "example": {
      "code": 1004,
      "message": "Campaign group 'Carshield_25May2026' not found.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f593"
    },
    "$$ref": "#/components/schemas/NotFoundError"
  }
  ```
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          429
        ],
        "description": "HTTP status code for Too Many Requests.",
        "example": 429
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the rate limit.",
        "example": "Too many requests. Rate limit exceeded."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f595"
      }
    },
    "example": {
      "code": 429,
      "message": "Too many requests. Rate limit exceeded.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f595"
    },
    "$$ref": "#/components/schemas/TooManyRequestsError"
  }
  ```
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "description": "Application error code for the internal server error.",
        "example": 1006
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the server error.",
        "example": "An unexpected error occurred while processing your request."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes. Include this when contacting support.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f596"
      }
    },
    "example": {
      "code": 1006,
      "message": "An unexpected error occurred while processing your request.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f596"
    },
    "$$ref": "#/components/schemas/InternalServerError"
  }
  ```
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          502
        ],
        "description": "HTTP status code for Bad Gateway.",
        "example": 502
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the gateway error.",
        "example": "The server received an invalid response from an upstream server."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f597"
      }
    },
    "example": {
      "code": 502,
      "message": "The server received an invalid response from an upstream server.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f597"
    },
    "$$ref": "#/components/schemas/BadGatewayError"
  }
  ```
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          503
        ],
        "description": "HTTP status code for Service Unavailable.",
        "example": 503
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the service unavailability.",
        "example": "Service is temporarily unavailable. Please try again later."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f598"
      }
    },
    "example": {
      "code": 503,
      "message": "Service is temporarily unavailable. Please try again later.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f598"
    },
    "$$ref": "#/components/schemas/ServiceUnavailableError"
  }
  ```
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          504
        ],
        "description": "HTTP status code for Gateway Timeout.",
        "example": 504
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the timeout.",
        "example": "The server did not receive a timely response from an upstream server."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f599"
      }
    },
    "example": {
      "code": 504,
      "message": "The server did not receive a timely response from an upstream server.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f599"
    },
    "$$ref": "#/components/schemas/GatewayTimeoutError"
  }
  ```

---

## 2. Native Campaign Manager: Contact Lists

### 2.1 Contact Lists: Create contact list

**Endpoint:** `POST /v3/campaign-management/campaigns/{campaignId}/contact-list`

Creates and activates a contact list for a campaign. The system can activate a contact list even if there are no contact records within it.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignId` | `path` | `string` | Yes | Campaign ID to which the contact list belongs. |

#### Request Body Schema

```json
{
  "type": "object",
  "required": [
    "supportedChannels"
  ],
  "properties": {
    "supportedChannels": {
      "type": "array",
      "items": {
        "type": "string",
        "enum": [
          "Voice",
          "SMS",
          "Email"
        ]
      },
      "description": "Supported channels for the contact list"
    },
    "activationTimeLagMinutes": {
      "type": "integer",
      "description": "Contact list activation time lag in minutes (0 = immediate activation, 180 = 3 hours delay). Required if activationDateTime is not provided.",
      "example": 180
    },
    "activationDateTime": {
      "type": "string",
      "description": "Contact list activation DateTimeStamp (format: YYYY-MM-DDTHH:MM). Required if activationTimeLagMinutes is not provided.",
      "example": "2025-09-24T18:47"
    }
  },
  "example": {
    "supportedChannels": [
      "Voice"
    ],
    "activationTimeLagMinutes": 180,
    "activationDateTime": "2025-09-24T18:47:00Z"
  },
  "$$ref": "#/components/schemas/CreateContactListRequest"
}
```

#### Responses

- **`201`** — Contact list created successfully
  ```json
  {
    "type": "object",
    "properties": {
      "outcome": {
        "type": "string",
        "enum": [
          "Success",
          "Failure"
        ],
        "description": "Outcome of the operation",
        "example": "Success"
      },
      "statusCode": {
        "type": "integer",
        "description": "0 for success, non-zero for failure or validation failure",
        "example": 0
      },
      "contactListId": {
        "type": "string",
        "description": "Contact List ID within the campaign (number only)",
        "example": "501"
      }
    },
    "example": {
      "success": {
        "summary": "Contact list created successfully",
        "value": {
          "outcome": "Success",
          "statusCode": 0,
          "contactListId": "501"
        }
      },
      "failure": {
        "summary": "Failed to create contact list",
        "value": {
          "outcome": "Failure",
          "statusCode": 400,
          "error": {
            "code": "InvalidRequest",
            "message": "Invalid request parameters"
          }
        }
      }
    },
    "$$ref": "#/components/schemas/CreateContactListResponse"
  }
  ```
- **`400`** — Invalid request
  ```json
  {
    "type": "object",
    "description": "Error response",
    "properties": {
      "code": {
        "type": "string",
        "description": "Error code"
      },
      "message": {
        "type": "string",
        "description": "Error description"
      }
    },
    "example": {
      "code": "InvalidRequest",
      "message": "Unsupported contact status: OPEN"
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 2.2 Contact Lists: Create contacts within a contact list

**Endpoint:** `POST /v3/campaign-management/campaigns/{campaignId}/contact-list/{contactListId}/contacts`

Creates contacts within a contact list (only if that contact list was created using API method). If the contact record is invalid, it will be added as INVALID and reflected in the 'Processed' and 'Invalid' counts. This is an Asynchronous operation. The values within the 'contactAttributes' param should conform to datatypes of the contact attributes as specified in the 'Field mapping' associated with the campaign.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignId` | `path` | `string` | Yes | Campaign ID to which the contact list belongs. |
| `contactListId` | `path` | `string` | Yes | Contact List ID (as a number string). |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "contacts": {
      "type": "array",
      "description": "Array of contact attributes, max 10 contacts per request",
      "items": {
        "type": "object",
        "required": [
          "contactAttributes"
        ],
        "properties": {
          "contactAttributes": {
            "type": "array",
            "description": "Array of field mapping field name & value pairs.",
            "items": {
              "type": "object",
              "properties": {
                "fieldName": {
                  "type": "string",
                  "description": "Field name"
                },
                "value": {
                  "type": "string",
                  "description": "Field value"
                }
              },
              "example": {
                "fieldName": "FirstName",
                "value": "John"
              }
            },
            "example": [
              {
                "fieldName": "FirstName",
                "value": "John"
              },
              {
                "fieldName": "LastName",
                "value": "Doe"
              },
              {
                "fieldName": "AccountStatus",
                "value": "Active"
              }
            ]
          }
        }
      }
    }
  },
  "$$ref": "#/components/schemas/CreateContactRequest"
}
```

#### Responses

- **`202`** — Request accepted
  ```json
  {
    "type": "object",
    "properties": {
      "outcome": {
        "type": "string",
        "enum": [
          "Queued",
          "Failed"
        ],
        "description": "Outcome of the operation",
        "example": "Queued"
      },
      "statusCode": {
        "type": "integer",
        "description": "0 for Queued, non-zero for Failed",
        "example": 0
      },
      "summary": {
        "type": "string",
        "description": "Summary of the operation",
        "example": "Queued for adding to the contact list"
      }
    },
    "example": {
      "outcome": "Queued",
      "statusCode": 0,
      "summary": "Queued for adding to the contact list"
    },
    "$$ref": "#/components/schemas/CreateContactResponse"
  }
  ```
- **`400`** — Invalid request
  ```json
  {
    "type": "object",
    "description": "Error response",
    "properties": {
      "code": {
        "type": "string",
        "description": "Error code"
      },
      "message": {
        "type": "string",
        "description": "Error description"
      }
    },
    "example": {
      "code": "InvalidRequest",
      "message": "Unsupported contact status: OPEN"
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 2.3 Contact Lists: Get Contact Lists within a Campaign

**Endpoint:** `GET /v3/campaign-management/campaigns/{campaignId}/contact-lists`

Retrieves all contact lists within a campaign, with optional filters for status and source.

This is the **v3** endpoint. Each contact list entry includes `contactListRecordsProcessed` (total processed records). For dialer counts, source file name, and per-status contact counts, use the **v4** endpoint (`GET /v4/campaign-management/campaigns/{campaignId}/contact-lists`).

**Caching:** Responses are cached for up to 30 seconds per campaign and filter combination.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignId` | `path` | `string` | Yes | Campaign ID. |
| `status` | `query` | `string` | No | Contact List Status filter (Active, Expired, UploadFailed, etc.) |
| `source` | `query` | `string` | No | Contact List Source filter (API, SFTP, ManualFile) |

#### Responses

- **`200`** — Contact lists retrieved successfully
  ```json
  {
    "type": "object",
    "description": "v3 response containing contact lists within a campaign. Each item includes `contactListRecordsProcessed` and excludes dialer count fields.",
    "required": [
      "outcome",
      "statusCode",
      "contactLists"
    ],
    "properties": {
      "outcome": {
        "type": "string",
        "enum": [
          "Success",
          "Failure"
        ],
        "description": "Outcome of the operation"
      },
      "statusCode": {
        "type": "integer",
        "description": "0 for success, non-zero for failure or validation failure"
      },
      "contactLists": {
        "type": "array",
        "description": "List of contact lists",
        "items": {
          "type": "object",
          "description": "Contact list metadata returned by the v3 API.",
          "properties": {
            "contactListId": {
              "type": "string",
              "description": "Contact list ID within the campaign (numeric string).",
              "example": "501"
            },
            "contactListStatus": {
              "type": "string",
              "description": "Contact list status (for example: Active, Expired, UploadFailed).",
              "example": "Active"
            },
            "contactListRecordsProcessed": {
              "type": "integer",
              "description": "Total processed records (valid + invalid) from the contact list target.",
              "example": 100
            },
            "contactListSource": {
              "type": "string",
              "description": "How the contact list was created (for example, API, SFTP, ManualFile).",
              "example": "API"
            },
            "dateOfCreation": {
              "type": "string",
              "format": "date-time",
              "description": "Date and time the contact list was created, in the campaign time zone.",
              "example": "2025-08-01T10:00:00"
            },
            "dateOfActivation": {
              "type": "string",
              "format": "date-time",
              "description": "Date and time the contact list was activated.",
              "example": "2025-08-01T12:00:00"
            },
            "dateOfExpiry": {
              "type": "string",
              "format": "date-time",
              "description": "Date and time the contact list expires.",
              "example": "2025-09-01T00:00:00"
            }
          },
          "$$ref": "#/components/schemas/ContactListInfo"
        }
      }
    },
    "$$ref": "#/components/schemas/GetContactListsResponse"
  }
  ```
- **`400`** — Invalid request
  ```json
  {
    "type": "object",
    "description": "Error response",
    "properties": {
      "code": {
        "type": "string",
        "description": "Error code"
      },
      "message": {
        "type": "string",
        "description": "Error description"
      }
    },
    "example": {
      "code": "InvalidRequest",
      "message": "Unsupported contact status: OPEN"
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 2.4 Contact Lists: Update a contact's status within a contact list

**Endpoint:** `PATCH /v3/campaign-management/campaigns/{campaignId}/contact-list/{contactListId}/contacts/{contactId}`

Updates a contact's status within a contact list. After update, system overwrites 'Latest Telephony Outcome' to blank and 'Latest Business Outcome' to 'Closed via API call' if status is CLOSED. This is an Asynchronous operation.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignId` | `path` | `string` | Yes | Campaign ID. |
| `contactListId` | `path` | `string` | Yes | Contact List ID (as a number string). |
| `contactId` | `path` | `string` | Yes | Contact Unique ID (Contact Phone or Customer Unique ID or Account Unique ID) |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "contactStatus": {
      "type": "string",
      "enum": [
        "CLOSED"
      ],
      "description": "Contact status (CLOSED)",
      "example": "CLOSED"
    }
  },
  "$$ref": "#/components/schemas/UpdateContactRequest"
}
```

#### Responses

- **`202`** — Request queued
  ```json
  {
    "type": "object",
    "properties": {
      "outcome": {
        "type": "string",
        "enum": [
          "Queued",
          "Failed"
        ],
        "description": "Outcome of the operation",
        "example": "Queued"
      },
      "statusCode": {
        "type": "integer",
        "description": "0 for Queued, non-zero for Failed",
        "example": 0
      },
      "summary": {
        "type": "string",
        "description": "Summary of the operation",
        "example": "Queued for updating the contact status"
      }
    },
    "example": {
      "outcome": "Queued",
      "statusCode": 0,
      "summary": "Queued for updating the contact status"
    },
    "$$ref": "#/components/schemas/UpdateContactResponse"
  }
  ```
- **`400`** — Invalid request
  ```json
  {
    "type": "object",
    "description": "Error response",
    "properties": {
      "code": {
        "type": "string",
        "description": "Error code"
      },
      "message": {
        "type": "string",
        "description": "Error description"
      }
    },
    "example": {
      "code": "InvalidRequest",
      "message": "Unsupported contact status: OPEN"
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 2.5 Contact Lists: Update contact list status

**Endpoint:** `PATCH /v3/campaign-management/campaigns/{campaignId}/contact-list/{contactListId}/status`

Updates the status of a contact list (e.g., EXPIRED). Note: This value is not case-sensitive.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignId` | `path` | `string` | Yes | Campaign ID. |
| `contactListId` | `path` | `string` | Yes | Contact List ID (as a number string). |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "contactListStatus": {
      "type": "string",
      "description": "Contact List Status (e.g., EXPIRED). Note: This value is not case-sensitive.",
      "example": "EXPIRED"
    }
  },
  "$$ref": "#/components/schemas/UpdateContactListStatusRequest"
}
```

#### Responses

- **`200`** — Contact list status updated successfully
  ```json
  {
    "type": "object",
    "properties": {
      "outcome": {
        "type": "string",
        "enum": [
          "Success",
          "Failure"
        ],
        "description": "Outcome of the operation"
      },
      "statusCode": {
        "type": "integer",
        "description": "0 for success, non-zero for failure or validation failure"
      },
      "contactLists": {
        "type": "array",
        "description": "List of contact lists",
        "items": {
          "type": "object",
          "properties": {
            "contactListId": {
              "type": "string",
              "description": "Contact List ID",
              "example": "501"
            },
            "contactListStatus": {
              "type": "string",
              "description": "Contact List Status",
              "example": "Active"
            },
            "contactListRecordCount": {
              "type": "integer",
              "description": "Number of records in the contact list",
              "example": 100
            },
            "contactListSource": {
              "type": "string",
              "description": "Source of the contact list",
              "example": "API"
            },
            "dateOfCreation": {
              "type": "string",
              "format": "date-time",
              "description": "Date of creation",
              "example": "2025-08-01T10:00:00Z"
            },
            "dateOfActivation": {
              "type": "string",
              "format": "date-time",
              "description": "Date of activation",
              "example": "2025-08-01T12:00:00Z"
            },
            "dateOfExpiry": {
              "type": "string",
              "format": "date-time",
              "description": "Date of expiry",
              "example": "2025-09-01T00:00:00Z"
            }
          }
        }
      }
    },
    "example": {
      "success": {
        "summary": "Contact list status updated successfully",
        "value": {
          "outcome": "Success",
          "statusCode": 0
        }
      },
      "failure": {
        "summary": "Failed to update contact list status",
        "value": {
          "outcome": "Failure",
          "statusCode": 400,
          "error": {
            "code": "InvalidStatus",
            "message": "Contact list status is invalid"
          }
        }
      }
    },
    "$$ref": "#/components/schemas/UpdateContactListStatusResponse"
  }
  ```
- **`400`** — Invalid request
  ```json
  {
    "type": "object",
    "description": "Error response",
    "properties": {
      "code": {
        "type": "string",
        "description": "Error code"
      },
      "message": {
        "type": "string",
        "description": "Error description"
      }
    },
    "example": {
      "code": "InvalidRequest",
      "message": "Unsupported contact status: OPEN"
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 2.6 Contact Lists: Update contact status across the campaign chain

**Endpoint:** `PATCH /v3/campaign-management/campaigns/{campaignId}/contacts/{contactId}`

Synchronously closes the specified contacts and returns the outcome in the same response. Contacts are identified using the same unique identifiers configured in your campaign field mappings, such as Contact Phone (format as per the associated field mapping) or Customer Unique ID or Account Unique ID (For more info, please refer to the [global variables help documentation](https://docs-campaign-for-contact-centers.webexcampaign.com/docs/global-variables)).

 By default, the API searches the specified campaign and any of its downstream target campaigns in the chain (across all active contact-lists associated with these campaigns), and closes the contact wherever it is found in a closeable state. Set `searchAcrossTheCampaignChain` to `no` to close the contact only in the campaign specified in the request path.

**Optional query parameters**

- `contactListId` - Search only the specific contact-list within the campaign specified in the request path. If `searchAcrossTheCampaignChain` is set to `yes` then all active contact-lists in the other downstream target campaigns in the chain are also searched.
- `fields` - Return specified contact field values in the response for the matching contact records (for example: FirstName, LastName, AmountDue).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `campaignId` | `path` | `string` | Yes | Campaign ID (as a string). All downstream target campaigns in the chain are included in the search. |
| `contactId` | `path` | `string` | Yes | Contact Unique ID (Contact Phone or Customer Unique ID or Account Unique ID) |
| `contactListId` | `query` | `string` | No | Optional. Search only the specific contact-list within the campaign specified in the request path. If `searchAcrossTheCampaignChain` is set to `yes`, then all active contact-lists in the other downstream target campaigns in the chain are also searched. When omitted, all active contact lists in that campaign are searched. |
| `fields` | `query` | `string` | No | Optional. Contact field names to include in the response (comma-separated names). |

#### Request Body Schema

```json
{
  "type": "object",
  "required": [
    "contactStatus"
  ],
  "properties": {
    "contactStatus": {
      "type": "string",
      "enum": [
        "CLOSED"
      ],
      "description": "Contact status to apply. Only CLOSED is supported.",
      "example": "CLOSED"
    },
    "searchAcrossTheCampaignChain": {
      "type": "string",
      "description": "Whether to close the contact across all campaigns in the chain. When omitted, all campaigns in the chain are included by default. Set to `no` to close only in the campaign specified in the request path. Valid values are 'yes', 'no'",
      "enum": [
        "yes",
        "no"
      ],
      "example": "yes"
    }
  },
  "$$ref": "#/components/schemas/UpdateContactStatusWithinCampaignChainRequest"
}
```

#### Responses

- **`200`** — Contact closed. See `outcome` and `records` for per-campaign details.
  ```json
  {
    "type": "object",
    "description": "Result of the \"close contact record\" request. Each item in `records` describes the outcome in the target campaign where the contact was found.",
    "required": [
      "outcome",
      "statusCode",
      "records"
    ],
    "properties": {
      "outcome": {
        "type": "string",
        "description": "Overall result: `Success` if closed everywhere a match was found; `PartialSuccess` if some matching contact records were closed but others were non-closeable; `NoChange` if none of the matching contact records could be closed; `Matching contact record not found.` if no match (HTTP 404).",
        "enum": [
          "Success",
          "PartialSuccess",
          "NoChange",
          "Matching contact record not found."
        ],
        "example": "Success"
      },
      "statusCode": {
        "type": "integer",
        "description": "0 for a completed API response.",
        "example": 0
      },
      "records": {
        "type": "array",
        "description": "Per-campaign close outcome.",
        "items": {
          "type": "object",
          "description": "Close outcome for one campaign.",
          "properties": {
            "updated": {
              "type": "boolean",
              "description": "True when the contact was closed in this campaign.",
              "example": true
            },
            "campaignId": {
              "type": "string",
              "description": "Campaign ID for this record.",
              "example": "CCV_1001"
            },
            "campaignName": {
              "type": "string",
              "description": "Campaign Name.",
              "example": "Renewals"
            },
            "contactListId": {
              "type": "string",
              "description": "Contact list ID within the campaign where the contact was matched.",
              "example": "501"
            },
            "matchedBy": {
              "type": "object",
              "additionalProperties": {
                "type": "string"
              },
              "description": "Field header and value used to match the contact in this campaign.",
              "example": {
                "ContactHome": "+12125550199"
              }
            },
            "fields": {
              "type": "object",
              "additionalProperties": true,
              "description": "Optional map of requested field names to values, present when the `fields` query parameter was supplied. Omitted when no fields were requested.",
              "example": {
                "FirstName": "John",
                "LastName": "Doe",
                "AmountDue": "100.00"
              }
            },
            "comment": {
              "type": "string",
              "description": "Per-record result message. `Closed.` when the contact was successfully closed (`updated: true`). When matched but in sent-to-dialer status, `Cannot close; already sent to dialer.` (`updated: false`).",
              "example": "Closed."
            }
          },
          "$$ref": "#/components/schemas/ContactCampaignUpdateResult"
        }
      }
    },
    "$$ref": "#/components/schemas/UpdateContactStatusResponse"
  }
  ```
- **`400`** — Invalid request (for example, unsupported contactStatus, missing contactStatus, invalid contactListId, or malformed fields query parameter).
  ```json
  {
    "type": "object",
    "description": "Error response",
    "properties": {
      "code": {
        "type": "string",
        "description": "Error code"
      },
      "message": {
        "type": "string",
        "description": "Error description"
      }
    },
    "example": {
      "code": "InvalidRequest",
      "message": "Unsupported contact status: OPEN"
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`403`** — This operation is not enabled for your organization.
  ```json
  {
    "type": "object",
    "description": "Error response",
    "properties": {
      "code": {
        "type": "string",
        "description": "Error code"
      },
      "message": {
        "type": "string",
        "description": "Error description"
      }
    },
    "example": {
      "code": "InvalidRequest",
      "message": "Unsupported contact status: OPEN"
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`404`** — No matching contact record found in any campaign in scope.
  ```json
  {
    "type": "object",
    "description": "Result of the \"close contact record\" request. Each item in `records` describes the outcome in the target campaign where the contact was found.",
    "required": [
      "outcome",
      "statusCode",
      "records"
    ],
    "properties": {
      "outcome": {
        "type": "string",
        "description": "Overall result: `Success` if closed everywhere a match was found; `PartialSuccess` if some matching contact records were closed but others were non-closeable; `NoChange` if none of the matching contact records could be closed; `Matching contact record not found.` if no match (HTTP 404).",
        "enum": [
          "Success",
          "PartialSuccess",
          "NoChange",
          "Matching contact record not found."
        ],
        "example": "Success"
      },
      "statusCode": {
        "type": "integer",
        "description": "0 for a completed API response.",
        "example": 0
      },
      "records": {
        "type": "array",
        "description": "Per-campaign close outcome.",
        "items": {
          "type": "object",
          "description": "Close outcome for one campaign.",
          "properties": {
            "updated": {
              "type": "boolean",
              "description": "True when the contact was closed in this campaign.",
              "example": true
            },
            "campaignId": {
              "type": "string",
              "description": "Campaign ID for this record.",
              "example": "CCV_1001"
            },
            "campaignName": {
              "type": "string",
              "description": "Campaign Name.",
              "example": "Renewals"
            },
            "contactListId": {
              "type": "string",
              "description": "Contact list ID within the campaign where the contact was matched.",
              "example": "501"
            },
            "matchedBy": {
              "type": "object",
              "additionalProperties": {
                "type": "string"
              },
              "description": "Field header and value used to match the contact in this campaign.",
              "example": {
                "ContactHome": "+12125550199"
              }
            },
            "fields": {
              "type": "object",
              "additionalProperties": true,
              "description": "Optional map of requested field names to values, present when the `fields` query parameter was supplied. Omitted when no fields were requested.",
              "example": {
                "FirstName": "John",
                "LastName": "Doe",
                "AmountDue": "100.00"
              }
            },
            "comment": {
              "type": "string",
              "description": "Per-record result message. `Closed.` when the contact was successfully closed (`updated: true`). When matched but in sent-to-dialer status, `Cannot close; already sent to dialer.` (`updated: false`).",
              "example": "Closed."
            }
          },
          "$$ref": "#/components/schemas/ContactCampaignUpdateResult"
        }
      }
    },
    "$$ref": "#/components/schemas/UpdateContactStatusResponse"
  }
  ```
- **`429`** — Rate limit exceeded.
  ```json
  {
    "type": "object",
    "description": "Error response",
    "properties": {
      "code": {
        "type": "string",
        "description": "Error code"
      },
      "message": {
        "type": "string",
        "description": "Error description"
      }
    },
    "example": {
      "code": "InvalidRequest",
      "message": "Unsupported contact status: OPEN"
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

## 3. Native Campaign Manager: DNC Lists

### 3.1 DNC Lists: Add Phone Number to DNC List

**Endpoint:** `POST /v3/campaign-management/dncList/{dncListName}/phoneNumber`

Adds a phone number to the specified Do Not Contact (DNC) list. This operation helps ensure compliance with applicable rules & regulations by preventing outbound calls to specific numbers.

**Note:** Phone numbers must be in E.164 format (e.g., +1234567890). Duplicate entries will be rejected with a 409 error.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `dncListName` | `path` | `string` | Yes | This is the Name of the DNC list to which you want to add a phone number. List names are case-sensitive and must be URL-encoded if they contain special characters. |

#### Request Body Schema

Phone number details to add to the DNC list

```json
{
  "type": "object",
  "required": [
    "phoneNumber",
    "source"
  ],
  "properties": {
    "phoneNumber": {
      "type": "string",
      "pattern": "^\\+[1-9]\\d{1,14}$",
      "description": "The phone number to add to the DNC list. Must be in E.164 format (e.g., +1234567890).",
      "example": "+1234567890"
    },
    "source": {
      "type": "string",
      "minLength": 1,
      "maxLength": 100,
      "description": "The source or origin of the DNC entry. This helps track where the request originated from.",
      "example": "customer-request"
    },
    "reason": {
      "type": "string",
      "maxLength": 500,
      "description": "Optional reason for adding the phone number to the DNC list. This can help with compliance documentation.",
      "example": "Customer requested to be removed from all marketing calls"
    }
  },
  "example": {
    "phoneNumber": "+1234567890",
    "source": "customer-request",
    "reason": "Customer opted out via email"
  },
  "$$ref": "#/components/schemas/DncEntryRequest"
}
```

#### Responses

- **`201`** — Phone number successfully added to the DNC list
  ```json
  {
    "type": "object",
    "properties": {
      "phoneNumber": {
        "type": "string",
        "pattern": "^\\+[1-9]\\d{1,14}$",
        "description": "The phone number in the DNC list, in E.164 format.",
        "example": "+1234567890"
      },
      "source": {
        "type": "string",
        "description": "The source or origin of the DNC entry.",
        "example": "customer-request"
      },
      "addedDate": {
        "type": "string",
        "format": "date-time",
        "description": "The date and time when the phone number was added to the DNC list.",
        "example": "2024-01-15T10:30:00Z"
      },
      "addedBy": {
        "type": "string",
        "description": "The user or system that added the phone number to the DNC list.",
        "example": "admin@example.com"
      },
      "reason": {
        "type": "string",
        "description": "The reason for adding the phone number to the DNC list, if provided.",
        "example": "Customer opted out via phone"
      },
      "lastModified": {
        "type": "string",
        "format": "date-time",
        "description": "The date and time when the DNC entry was last modified.",
        "example": "2024-01-15T10:30:00Z"
      }
    },
    "example": {
      "phoneNumber": "+1234567890",
      "source": "customer-request",
      "addedDate": "2024-01-15T10:30:00Z",
      "addedBy": "admin@example.com",
      "reason": "Customer opted out via phone",
      "lastModified": "2024-01-15T10:30:00Z"
    },
    "$$ref": "#/components/schemas/DncEntryResponse"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1001,
          1002,
          1003,
          1004,
          1005,
          1006,
          1007,
          1008,
          1010
        ],
        "description": "Mandatory field missing - Source should not be empty",
        "example": 1001
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining what went wrong with the request.",
        "example": "Invalid phone number format. Phone numbers must be in E.164 format."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594b"
      }
    },
    "example": {
      "code": 1001,
      "message": "Mandatory field missing - Source should not be empty",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594b"
    },
    "$$ref": "#/components/schemas/BadRequestError"
  }
  ```
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          401
        ],
        "description": "HTTP status code for Unauthorized.",
        "example": 401
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the authentication failure.",
        "example": "Invalid or expired access token."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f591"
      }
    },
    "example": {
      "code": 401,
      "message": "Invalid or expired access token.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f591"
    },
    "$$ref": "#/components/schemas/UnauthorizedError"
  }
  ```
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed. User lacks required permissions to manage DNC lists.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          403
        ],
        "description": "HTTP status code for Forbidden.",
        "example": 403
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the authorization failure.",
        "example": "User lacks required permissions to manage DNC lists."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f592"
      }
    },
    "example": {
      "code": 403,
      "message": "User lacks required permissions to manage DNC lists.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f592"
    },
    "$$ref": "#/components/schemas/ForbiddenError"
  }
  ```
- **`404`** — Not Found: The specified DNC list does not exist or the user does not have access to it.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1001,
          1002,
          1003,
          1004,
          1005,
          1006,
          1007,
          1008,
          1010
        ],
        "description": "PhoneNumber +1234567890 not found in DNC List 'AT_DNC_DND'",
        "example": 1004
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining what resource was not found.",
        "example": "Phone number +1234567890 not found in DNC list 'corporate-dnc-list'"
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f593"
      }
    },
    "example": {
      "code": 1001,
      "message": "Phone number +1234567890 not found in DNC list 'corporate-dnc-list'",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f593"
    },
    "$$ref": "#/components/schemas/NotFoundError"
  }
  ```
- **`409`** — Conflict: The phone number already exists in the specified DNC list.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          409
        ],
        "description": "HTTP status code for Conflict.",
        "example": 409
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the conflict.",
        "example": "Phone number +1234567890 already exists in DNC list 'corporate-dnc-list'"
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594"
      }
    },
    "example": {
      "code": 409,
      "message": "Phone number +1234567890 already exists in DNC list 'corporate-dnc-list'",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594"
    },
    "$$ref": "#/components/schemas/ConflictError"
  }
  ```
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          429
        ],
        "description": "HTTP status code for Too Many Requests.",
        "example": 429
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the rate limit.",
        "example": "Too many requests. Rate limit exceeded."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f595"
      }
    },
    "example": {
      "code": 429,
      "message": "Too many requests. Rate limit exceeded.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f595"
    },
    "$$ref": "#/components/schemas/TooManyRequestsError"
  }
  ```
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1006
        ],
        "description": "An unexpected error occurred while processing your request. Contact https://developer.webex.com/support for assistance.",
        "example": 1006
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the server error.",
        "example": "An unexpected error occurred while processing your request."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes. Include this when contacting support.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f596"
      }
    },
    "example": {
      "code": 1006,
      "message": "An unexpected error occurred while processing your request.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f596"
    },
    "$$ref": "#/components/schemas/InternalServerError"
  }
  ```
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          502
        ],
        "description": "HTTP status code for Bad Gateway.",
        "example": 502
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the gateway error.",
        "example": "The server received an invalid response from an upstream server."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f597"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the gateway error.",
        "properties": {
          "upstreamService": {
            "type": "string",
            "description": "The upstream service that failed",
            "example": "dnc-service"
          },
          "retryRecommended": {
            "type": "boolean",
            "description": "Whether retrying the request is recommended",
            "example": true
          }
        }
      }
    },
    "example": {
      "code": 502,
      "message": "The server received an invalid response from an upstream server.",
      "trackingId": "WXC-12345-67897",
      "details": {
        "upstreamService": "dnc-service",
        "retryRecommended": true
      }
    },
    "$$ref": "#/components/schemas/BadGatewayError"
  }
  ```
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          503
        ],
        "description": "HTTP status code for Service Unavailable.",
        "example": 503
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the service unavailability.",
        "example": "Service is temporarily unavailable due to maintenance."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "WXC-12345-67898"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the service unavailability.",
        "properties": {
          "maintenanceWindow": {
            "type": "object",
            "description": "Information about planned maintenance",
            "properties": {
              "startTime": {
                "type": "string",
                "format": "date-time",
                "example": "2024-01-15T02:00:00Z"
              },
              "endTime": {
                "type": "string",
                "format": "date-time",
                "example": "2024-01-15T04:00:00Z"
              }
            }
          },
          "retryAfter": {
            "type": "integer",
            "description": "Number of seconds to wait before retrying",
            "example": 3600
          }
        }
      }
    },
    "example": {
      "code": 503,
      "message": "Service is temporarily unavailable due to maintenance.",
      "trackingId": "WXC-12345-67898",
      "details": {
        "maintenanceWindow": {
          "startTime": "2024-01-15T02:00:00Z",
          "endTime": "2024-01-15T04:00:00Z"
        },
        "retryAfter": 3600
      }
    },
    "$$ref": "#/components/schemas/ServiceUnavailableError"
  }
  ```
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          504
        ],
        "description": "HTTP status code for Gateway Timeout.",
        "example": 504
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the timeout.",
        "example": "The server did not receive a timely response from an upstream server."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "WXC-12345-67899"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the timeout.",
        "properties": {
          "timeoutDuration": {
            "type": "integer",
            "description": "The timeout duration in seconds",
            "example": 30
          },
          "upstreamService": {
            "type": "string",
            "description": "The upstream service that timed out",
            "example": "dnc-database"
          },
          "retryRecommended": {
            "type": "boolean",
            "description": "Whether retrying the request is recommended",
            "example": true
          }
        }
      }
    },
    "example": {
      "code": 504,
      "message": "The server did not receive a timely response from an upstream server.",
      "trackingId": "WXC-12345-67899",
      "details": {
        "timeoutDuration": 30,
        "upstreamService": "dnc-database",
        "retryRecommended": true
      }
    },
    "$$ref": "#/components/schemas/GatewayTimeoutError"
  }
  ```

---

### 3.2 DNC Lists: Get Phone Number from DNC List

**Endpoint:** `GET /v3/campaign-management/dncList/{dncListName}/phoneNumber/{phoneNumber}`

Retrieves details of a specific phone number from the specified Do Not Contact (DNC) list. This operation allows you to check if a number is present in the list and view associated metadata.

**Note:** Phone numbers must be URL-encoded and in E.164 format (e.g., %2B1234567890 for +1234567890).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `dncListName` | `path` | `string` | Yes | The name of the DNC list to search in. List names are case-sensitive and must be URL-encoded if they contain special characters. |
| `phoneNumber` | `path` | `string` | Yes | The phone number to retrieve from the DNC list. Must be URL-encoded and in E.164 format (e.g., %2B1234567890 for +1234567890). |

#### Responses

- **`200`** — Phone number details successfully retrieved from the DNC list
  ```json
  {
    "type": "object",
    "properties": {
      "phoneNumber": {
        "type": "string",
        "pattern": "^\\+[1-9]\\d{1,14}$",
        "description": "The phone number in the DNC list, in E.164 format.",
        "example": "+1234567890"
      },
      "source": {
        "type": "string",
        "description": "The source or origin of the DNC entry.",
        "example": "customer-request"
      },
      "addedDate": {
        "type": "string",
        "format": "date-time",
        "description": "The date and time when the phone number was added to the DNC list.",
        "example": "2024-01-15T10:30:00Z"
      },
      "addedBy": {
        "type": "string",
        "description": "The user or system that added the phone number to the DNC list.",
        "example": "admin@example.com"
      },
      "reason": {
        "type": "string",
        "description": "The reason for adding the phone number to the DNC list, if provided.",
        "example": "Customer opted out via phone"
      },
      "lastModified": {
        "type": "string",
        "format": "date-time",
        "description": "The date and time when the DNC entry was last modified.",
        "example": "2024-01-15T10:30:00Z"
      }
    },
    "example": {
      "phoneNumber": "+1234567890",
      "source": "customer-request",
      "addedDate": "2024-01-15T10:30:00Z",
      "addedBy": "admin@example.com",
      "reason": "Customer opted out via phone",
      "lastModified": "2024-01-15T10:30:00Z"
    },
    "$$ref": "#/components/schemas/DncEntryResponse"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1001,
          1002,
          1003,
          1004,
          1005,
          1006,
          1007,
          1008,
          1010
        ],
        "description": "Mandatory field missing - Source should not be empty",
        "example": 1001
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining what went wrong with the request.",
        "example": "Invalid phone number format. Phone numbers must be in E.164 format."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594b"
      }
    },
    "example": {
      "code": 1001,
      "message": "Mandatory field missing - Source should not be empty",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594b"
    },
    "$$ref": "#/components/schemas/BadRequestError"
  }
  ```
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          401
        ],
        "description": "HTTP status code for Unauthorized.",
        "example": 401
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the authentication failure.",
        "example": "Invalid or expired access token."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f591"
      }
    },
    "example": {
      "code": 401,
      "message": "Invalid or expired access token.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f591"
    },
    "$$ref": "#/components/schemas/UnauthorizedError"
  }
  ```
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed. User lacks required permissions to view DNC lists.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          403
        ],
        "description": "HTTP status code for Forbidden.",
        "example": 403
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the authorization failure.",
        "example": "User lacks required permissions to manage DNC lists."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f592"
      }
    },
    "example": {
      "code": 403,
      "message": "User lacks required permissions to manage DNC lists.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f592"
    },
    "$$ref": "#/components/schemas/ForbiddenError"
  }
  ```
- **`404`** — Not Found: The specified DNC list does not exist, the phone number is not found in the list, or the user does not have access to it.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1001,
          1002,
          1003,
          1004,
          1005,
          1006,
          1007,
          1008,
          1010
        ],
        "description": "PhoneNumber +1234567890 not found in DNC List 'AT_DNC_DND'",
        "example": 1004
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining what resource was not found.",
        "example": "Phone number +1234567890 not found in DNC list 'corporate-dnc-list'"
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f593"
      }
    },
    "example": {
      "code": 1001,
      "message": "Phone number +1234567890 not found in DNC list 'corporate-dnc-list'",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f593"
    },
    "$$ref": "#/components/schemas/NotFoundError"
  }
  ```
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          429
        ],
        "description": "HTTP status code for Too Many Requests.",
        "example": 429
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the rate limit.",
        "example": "Too many requests. Rate limit exceeded."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f595"
      }
    },
    "example": {
      "code": 429,
      "message": "Too many requests. Rate limit exceeded.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f595"
    },
    "$$ref": "#/components/schemas/TooManyRequestsError"
  }
  ```
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1006
        ],
        "description": "An unexpected error occurred while processing your request. Contact https://developer.webex.com/support for assistance.",
        "example": 1006
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the server error.",
        "example": "An unexpected error occurred while processing your request."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes. Include this when contacting support.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f596"
      }
    },
    "example": {
      "code": 1006,
      "message": "An unexpected error occurred while processing your request.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f596"
    },
    "$$ref": "#/components/schemas/InternalServerError"
  }
  ```
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          502
        ],
        "description": "HTTP status code for Bad Gateway.",
        "example": 502
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the gateway error.",
        "example": "The server received an invalid response from an upstream server."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f597"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the gateway error.",
        "properties": {
          "upstreamService": {
            "type": "string",
            "description": "The upstream service that failed",
            "example": "dnc-service"
          },
          "retryRecommended": {
            "type": "boolean",
            "description": "Whether retrying the request is recommended",
            "example": true
          }
        }
      }
    },
    "example": {
      "code": 502,
      "message": "The server received an invalid response from an upstream server.",
      "trackingId": "WXC-12345-67897",
      "details": {
        "upstreamService": "dnc-service",
        "retryRecommended": true
      }
    },
    "$$ref": "#/components/schemas/BadGatewayError"
  }
  ```
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          503
        ],
        "description": "HTTP status code for Service Unavailable.",
        "example": 503
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the service unavailability.",
        "example": "Service is temporarily unavailable due to maintenance."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "WXC-12345-67898"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the service unavailability.",
        "properties": {
          "maintenanceWindow": {
            "type": "object",
            "description": "Information about planned maintenance",
            "properties": {
              "startTime": {
                "type": "string",
                "format": "date-time",
                "example": "2024-01-15T02:00:00Z"
              },
              "endTime": {
                "type": "string",
                "format": "date-time",
                "example": "2024-01-15T04:00:00Z"
              }
            }
          },
          "retryAfter": {
            "type": "integer",
            "description": "Number of seconds to wait before retrying",
            "example": 3600
          }
        }
      }
    },
    "example": {
      "code": 503,
      "message": "Service is temporarily unavailable due to maintenance.",
      "trackingId": "WXC-12345-67898",
      "details": {
        "maintenanceWindow": {
          "startTime": "2024-01-15T02:00:00Z",
          "endTime": "2024-01-15T04:00:00Z"
        },
        "retryAfter": 3600
      }
    },
    "$$ref": "#/components/schemas/ServiceUnavailableError"
  }
  ```
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          504
        ],
        "description": "HTTP status code for Gateway Timeout.",
        "example": 504
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the timeout.",
        "example": "The server did not receive a timely response from an upstream server."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "WXC-12345-67899"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the timeout.",
        "properties": {
          "timeoutDuration": {
            "type": "integer",
            "description": "The timeout duration in seconds",
            "example": 30
          },
          "upstreamService": {
            "type": "string",
            "description": "The upstream service that timed out",
            "example": "dnc-database"
          },
          "retryRecommended": {
            "type": "boolean",
            "description": "Whether retrying the request is recommended",
            "example": true
          }
        }
      }
    },
    "example": {
      "code": 504,
      "message": "The server did not receive a timely response from an upstream server.",
      "trackingId": "WXC-12345-67899",
      "details": {
        "timeoutDuration": 30,
        "upstreamService": "dnc-database",
        "retryRecommended": true
      }
    },
    "$$ref": "#/components/schemas/GatewayTimeoutError"
  }
  ```

---

### 3.3 DNC Lists: Remove Phone Number from DNC List

**Endpoint:** `DELETE /v3/campaign-management/dncList/{dncListName}/phoneNumber/{phoneNumber}`

Removes a phone number from the specified Do Not Contact (DNC) list. This operation allows administrators to remove numbers that should no longer be blocked from receiving calls.

**Note:** Phone numbers must be URL-encoded and in E.164 format (e.g., +1234567890 for +1234567890). If the number doesn't exist in the list, a 404 error will be returned.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `dncListName` | `path` | `string` | Yes | The name of the DNC list to remove the phone number from. List names are case-sensitive and must be URL-encoded if they contain special characters. |
| `phoneNumber` | `path` | `string` | Yes | The phone number to remove from the DNC list. Must be URL-encoded and in E.164 format (e.g., %2B1234567890 for +1234567890). |

#### Responses

- **`204`** — Phone number successfully removed from the DNC list. No content is returned.
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1001,
          1002,
          1003,
          1004,
          1005,
          1006,
          1007,
          1008,
          1010
        ],
        "description": "Mandatory field missing - Source should not be empty",
        "example": 1001
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining what went wrong with the request.",
        "example": "Invalid phone number format. Phone numbers must be in E.164 format."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594b"
      }
    },
    "example": {
      "code": 1001,
      "message": "Mandatory field missing - Source should not be empty",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f594b"
    },
    "$$ref": "#/components/schemas/BadRequestError"
  }
  ```
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          401
        ],
        "description": "HTTP status code for Unauthorized.",
        "example": 401
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the authentication failure.",
        "example": "Invalid or expired access token."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f591"
      }
    },
    "example": {
      "code": 401,
      "message": "Invalid or expired access token.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f591"
    },
    "$$ref": "#/components/schemas/UnauthorizedError"
  }
  ```
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed. User lacks required permissions to manage DNC lists.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          403
        ],
        "description": "HTTP status code for Forbidden.",
        "example": 403
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the authorization failure.",
        "example": "User lacks required permissions to manage DNC lists."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f592"
      }
    },
    "example": {
      "code": 403,
      "message": "User lacks required permissions to manage DNC lists.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f592"
    },
    "$$ref": "#/components/schemas/ForbiddenError"
  }
  ```
- **`404`** — Not Found: The specified DNC list does not exist, the phone number is not found in the list, or the user does not have access to it.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1001,
          1002,
          1003,
          1004,
          1005,
          1006,
          1007,
          1008,
          1010
        ],
        "description": "PhoneNumber +1234567890 not found in DNC List 'AT_DNC_DND'",
        "example": 1004
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining what resource was not found.",
        "example": "Phone number +1234567890 not found in DNC list 'corporate-dnc-list'"
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f593"
      }
    },
    "example": {
      "code": 1001,
      "message": "Phone number +1234567890 not found in DNC list 'corporate-dnc-list'",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f593"
    },
    "$$ref": "#/components/schemas/NotFoundError"
  }
  ```
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          429
        ],
        "description": "HTTP status code for Too Many Requests.",
        "example": 429
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the rate limit.",
        "example": "Too many requests. Rate limit exceeded."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f595"
      }
    },
    "example": {
      "code": 429,
      "message": "Too many requests. Rate limit exceeded.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f595"
    },
    "$$ref": "#/components/schemas/TooManyRequestsError"
  }
  ```
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          1006
        ],
        "description": "An unexpected error occurred while processing your request. Contact https://developer.webex.com/support for assistance.",
        "example": 1006
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the server error.",
        "example": "An unexpected error occurred while processing your request."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes. Include this when contacting support.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f596"
      }
    },
    "example": {
      "code": 1006,
      "message": "An unexpected error occurred while processing your request.",
      "trackingId": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f596"
    },
    "$$ref": "#/components/schemas/InternalServerError"
  }
  ```
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          502
        ],
        "description": "HTTP status code for Bad Gateway.",
        "example": 502
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the gateway error.",
        "example": "The server received an invalid response from an upstream server."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "GTWY_e6763c9a-71b2-4515-ad5b-89260f7f597"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the gateway error.",
        "properties": {
          "upstreamService": {
            "type": "string",
            "description": "The upstream service that failed",
            "example": "dnc-service"
          },
          "retryRecommended": {
            "type": "boolean",
            "description": "Whether retrying the request is recommended",
            "example": true
          }
        }
      }
    },
    "example": {
      "code": 502,
      "message": "The server received an invalid response from an upstream server.",
      "trackingId": "WXC-12345-67897",
      "details": {
        "upstreamService": "dnc-service",
        "retryRecommended": true
      }
    },
    "$$ref": "#/components/schemas/BadGatewayError"
  }
  ```
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          503
        ],
        "description": "HTTP status code for Service Unavailable.",
        "example": 503
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the service unavailability.",
        "example": "Service is temporarily unavailable due to maintenance."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "WXC-12345-67898"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the service unavailability.",
        "properties": {
          "maintenanceWindow": {
            "type": "object",
            "description": "Information about planned maintenance",
            "properties": {
              "startTime": {
                "type": "string",
                "format": "date-time",
                "example": "2024-01-15T02:00:00Z"
              },
              "endTime": {
                "type": "string",
                "format": "date-time",
                "example": "2024-01-15T04:00:00Z"
              }
            }
          },
          "retryAfter": {
            "type": "integer",
            "description": "Number of seconds to wait before retrying",
            "example": 3600
          }
        }
      }
    },
    "example": {
      "code": 503,
      "message": "Service is temporarily unavailable due to maintenance.",
      "trackingId": "WXC-12345-67898",
      "details": {
        "maintenanceWindow": {
          "startTime": "2024-01-15T02:00:00Z",
          "endTime": "2024-01-15T04:00:00Z"
        },
        "retryAfter": 3600
      }
    },
    "$$ref": "#/components/schemas/ServiceUnavailableError"
  }
  ```
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.
  ```json
  {
    "type": "object",
    "required": [
      "code",
      "message"
    ],
    "properties": {
      "code": {
        "type": "integer",
        "enum": [
          504
        ],
        "description": "HTTP status code for Gateway Timeout.",
        "example": 504
      },
      "message": {
        "type": "string",
        "description": "A detailed error message explaining the timeout.",
        "example": "The server did not receive a timely response from an upstream server."
      },
      "trackingId": {
        "type": "string",
        "description": "A unique identifier for this error that can be used for debugging purposes.",
        "example": "WXC-12345-67899"
      },
      "details": {
        "type": "object",
        "description": "Additional details about the timeout.",
        "properties": {
          "timeoutDuration": {
            "type": "integer",
            "description": "The timeout duration in seconds",
            "example": 30
          },
          "upstreamService": {
            "type": "string",
            "description": "The upstream service that timed out",
            "example": "dnc-database"
          },
          "retryRecommended": {
            "type": "boolean",
            "description": "Whether retrying the request is recommended",
            "example": true
          }
        }
      }
    },
    "example": {
      "code": 504,
      "message": "The server did not receive a timely response from an upstream server.",
      "trackingId": "WXC-12345-67899",
      "details": {
        "timeoutDuration": 30,
        "upstreamService": "dnc-database",
        "retryRecommended": true
      }
    },
    "$$ref": "#/components/schemas/GatewayTimeoutError"
  }
  ```

---
