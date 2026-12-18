# Webex Contact Center: Desktop Documentation & Schema Reference

This document is an automated structured reference of all API endpoints under **Webex Contact Center: Desktop**, including OpenAPI specifications, HTTP methods, paths, parameters, request body schemas, and response schemas.

## Table of Contents

- [1. Desktop: Agents](#1-desktop--agents)
- [2. Desktop: Call Monitoring](#2-desktop--call-monitoring)
- [3. Desktop: Callback Schedule](#3-desktop--callback-schedule)
- [4. Desktop: Tasks Call Control](#4-desktop--tasks-call-control)

---

## 1. Desktop: Agents

### 1.1 Agents: Buddy Agents List

**Endpoint:** `POST /v1/agents/buddyList`

Returns the list of agents in the given state and media according to agent profile settings. Requires an agent or supervisor access token with the 'cjp:user' scope.

#### Request Body Schema

```json
{
  "properties": {
    "agentProfileId": {
      "description": "The profile ID of a particular agent. Can be obtained from [Users API](/docs/users), maximum length 36 characters.",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    },
    "mediaType": {
      "description": "The media type for the request. The supported values are ```telephony```, ```chat```, ```social```, ```email```, ```workItem``` and ```customMessaging```.",
      "type": "string",
      "example": "telephony"
    },
    "state": {
      "description": "It represents the current state of the returned agents which can be either ```Available``` or ```Idle```. If state is omitted from the payload, the API will return a list of both available and idle agents. This is useful for consult scenarios, since consulting an idle agent is also supported.",
      "type": "string",
      "example": "Available"
    }
  },
  "required": [
    "agentProfileId",
    "mediaType"
  ],
  "type": "object",
  "description": "Request payload to retrieve buddy agents.",
  "$$ref": "#/components/schemas/BuddyAgentRequest"
}
```

#### Responses

- **`202`** — The buddy agents request was accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 1.2 Agents: Get Agent Activities

**Endpoint:** `GET /v1/agents/activities`

Retrieve agent activities. Requires a bearer access token authorized to access the requested organization and agent data. Results are sorted by start time in ascending order.
Maximum number of records that can be fetched for the given from and to is 10,000. 
For this API, response compression using gzip can be enabled by including 'Accept-Encoding' header  in the request with its value as 'gzip'. 
The response will be compressed only if its size exceeds 1 MB.
If the header is not present in the request or if gzip is not listed as one of the encodings in the header's value (comma separated encodings), then API response will not be compressed and this can impact the latency as observed from clients.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `agentIds` | `query` | `array` | No | Filter agent activities by agent ids separated with commas if more than one value (max 100). By default, there is no agent filtering. |
| `teamIds` | `query` | `array` | No | Filter agent activities by team ids separated with commas if more than one value (max 100). By default, there is no team filtering. |
| `channelTypes` | `query` | `array` | No | Channel type(s) permitted in response. Separate values with commas. Must be lowercase. By default, there is no channelType filtering. |
| `from` | `query` | `integer` | Yes | Filter agent activities created after given epoch timestamp in UTC (in milliseconds). |
| `to` | `query` | `integer` | No | Filter agent activities created before given epoch timestamp in UTC (in milliseconds). If unspecified, queries up to the present.  The difference between to and from timestamps must be less than 24 hours (86400000 milli seconds) |
| `pageSize` | `query` | `integer` | No | Maximum page size in response. Maximum allowed value is 1000. Defaults to 100 items per page. |
| `page` | `query` | `integer` | No | Page number to be passed. Maximum number of records that can be fetched for the given from and to is 10,000. So maximum page number allowed is based on it. Defaults to 0. |
| `orgId` | `query` | `string` | No | Organization ID to use for this operation. If unspecified, inferred from token. Token must have permission to interact with this organization. |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes.  |

#### Responses

- **`200`** — OK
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
            "description": "Organization ID to which resources belong.",
            "example": "3dae8fdd-06e2-411a-9035-51f3719f5b65"
          }
        },
        "description": "Response metadata."
      },
      "data": {
        "type": "array",
        "description": "List of agent activities retrieved according to query parameters.",
        "items": {
          "required": [
            "active",
            "agentDn",
            "agentId",
            "agentLogin",
            "agentName",
            "agentSessionId",
            "channelId",
            "channelType",
            "currentState",
            "endTime",
            "idleCode",
            "idleCodeName",
            "isLogin",
            "mmProfileType",
            "queueId",
            "queueName",
            "reason",
            "siteId",
            "siteName",
            "startTime",
            "subChannelType",
            "taskId",
            "teamId",
            "teamName",
            "wrapupCodeName"
          ],
          "type": "object",
          "properties": {
            "active": {
              "type": "boolean",
              "description": "Active indicates whether the activity is completed (false) or in progress (true).",
              "example": true
            },
            "agentId": {
              "type": "string",
              "description": "Unique identifier of an agent.",
              "example": "AWn8XmdC-MmYjwcdYK2i"
            },
            "agentDn": {
              "type": "string",
              "description": "Dialed number for the agent.",
              "example": "5555555"
            },
            "agentLogin": {
              "type": "string",
              "description": "Login username of the agent.",
              "example": "agent@mailinator.com"
            },
            "agentSessionId": {
              "type": "string",
              "description": "Agent Session Id",
              "example": "72a79e8b-6d2e-4423-869a-01bfebc081e6"
            },
            "agentName": {
              "type": "string",
              "description": "The name of the agent.",
              "example": "John Smith"
            },
            "currentState": {
              "type": "string",
              "description": "The activity state (e.g. idle, available, connected, etc.).",
              "example": "idle"
            },
            "siteId": {
              "type": "string",
              "description": "Unique identifier for a site.",
              "example": "AWn8XmdC-MmYjwcdYK2i"
            },
            "siteName": {
              "type": "string",
              "description": "The name of the site.",
              "example": "Austin"
            },
            "teamId": {
              "type": "string",
              "description": "Unique identifier for a team.",
              "example": "AWn8XmdC-MmYjwcdYK2i"
            },
            "teamName": {
              "type": "string",
              "description": "The name of the team.",
              "example": "email"
            },
            "isLogin": {
              "type": "integer",
              "description": "Indicates whether the activity was the login event (1) or not (0).",
              "format": "int32",
              "example": 1
            },
            "taskId": {
              "type": "string",
              "description": "Unique identifier for a task.",
              "example": "35d88b03-6c43-45e4-9fba-99b728ad4750"
            },
            "channelId": {
              "type": "string",
              "description": "Unique identifier for the channel.",
              "example": "35d88b03-6c43-45e4-9fba-99b728ad4750"
            },
            "channelType": {
              "type": "string",
              "description": "Channel type for the activity (e.g. email, telephony, chat, etc.).",
              "example": "email"
            },
            "subChannelType": {
              "type": "string",
              "description": "SubChannel type for the activity.",
              "example": "email"
            },
            "idleCodeName": {
              "type": "string",
              "description": "In case of an idle activity, it will have an idle code attached with it (e.g. Break, Meeting, Lunch, etc.).",
              "example": "Break"
            },
            "idleCode": {
              "type": "string",
              "description": "Unique identifier for the idle code.",
              "example": "AWn8XmdC-MmYjwcdYK2i"
            },
            "queueId": {
              "type": "string",
              "description": "Unique identifier for the queue.",
              "example": "AWn8XmdC-MmYjwcdYK2i"
            },
            "queueName": {
              "type": "string",
              "description": "The name of the Queue.",
              "example": "Support Queue"
            },
            "wrapupCodeName": {
              "type": "string",
              "description": "Selected wrapup code upon finished task.",
              "example": "Sale"
            },
            "reason": {
              "type": "string",
              "description": "Reason",
              "example": "reason"
            },
            "startTime": {
              "type": "integer",
              "description": "Epoch timestamp in milliseconds of the start of the activity.",
              "format": "int64",
              "example": 1605169648658
            },
            "endTime": {
              "type": "integer",
              "description": "Epoch timestamp in milliseconds of the end of the activity. If active, it will be -1.",
              "format": "int64",
              "example": 1605169648658
            },
            "mmProfileType": {
              "type": "string",
              "description": "Multimedia profile type",
              "example": "blended"
            }
          },
          "description": "List of agent activities retrieved according to query parameters.",
          "$$ref": "#/components/schemas/AgentActivity"
        }
      }
    },
    "description": "Response wrapper for agent activities.",
    "$$ref": "#/components/schemas/AgentActivitiesApiResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "List of operation errors.",
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "description": "Operation-level error detail.",
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "An object containing details about the error."
      }
    },
    "description": "Standard error response wrapper.",
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "List of operation errors.",
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "description": "Operation-level error detail.",
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "An object containing details about the error."
      }
    },
    "description": "Standard error response wrapper.",
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`403`** — Forbidden
- **`413`** — Content Too Large
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "List of operation errors.",
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "description": "Operation-level error detail.",
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "An object containing details about the error."
      }
    },
    "description": "Standard error response wrapper.",
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`422`** — Unprocessable Entity
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "List of operation errors.",
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "description": "Operation-level error detail.",
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "An object containing details about the error."
      }
    },
    "description": "Standard error response wrapper.",
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`503`** — The service is currently unavailable to serve the requests

---

### 1.3 Agents: Get Agent Statistics

**Endpoint:** `GET /v1/agents/statistics`

Retrieve agent statistics for the specified time duration and interval. Requires a bearer access token authorized to access the requested organization and agent data.
For this API, response compression using gzip can be enabled by including 'Accept-Encoding' header  in the request with its value as 'gzip'. 
The response will be compressed only if its size exceeds 1 MB.
If the header is not present in the request or if gzip is not listed as one of the encodings in the header's value (comma separated encodings), then API response will not be compressed and this can impact the latency as observed from clients.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `from` | `query` | `integer` | Yes | Start time for the query (in epoch milliseconds). Any epoch time can be passed in the input, from date will be rounded down to nearest 15 minute window. For example, epoch time of 12:05 will be rounded down to 12:00. |
| `to` | `query` | `integer` | Yes | End time for the query (in epoch milliseconds). Any epoch time can be passed in the input, from date will be rounded down to nearest 15 minute window. For example, epoch time of 12:55 will be rounded down to 12:45.  The difference between to and from time must be less than 24 hours (86400000 milliseconds). |
| `interval` | `query` | `integer` | No | Time interval (in minutes) to chunk statistics by i.e. break up the entire from-to timeframe by this interval amount so that statistics can be viewed incrementally. Supported values are 15, 30, or 60. |
| `agentIds` | `query` | `array` | No | Comma-separated list of agent IDs. A maximum of 100 values is permitted. If values are not provided, all agents of an organization are returned. |
| `orgId` | `query` | `string` | No | Organization ID to use for this operation. If unspecified, inferred from token. Token must have permission to interact with this organization. |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes.  |

#### Responses

- **`200`** — OK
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
            "description": "Organization ID to which resources belong.",
            "example": "3dae8fdd-06e2-411a-9035-51f3719f5b65"
          }
        },
        "description": "Response metadata."
      },
      "data": {
        "type": "array",
        "description": "List of Agent Statistics records retrieved according to query parameters.",
        "items": {
          "required": [
            "channels"
          ],
          "type": "object",
          "properties": {
            "intervalStartTime": {
              "type": "integer",
              "description": "Time in GMT",
              "format": "int64",
              "example": 1591702200000
            },
            "agentId": {
              "type": "string",
              "description": "The ID of the agent.",
              "example": "06ce7234-dd3e-49e2-8763-d93766739d"
            },
            "agentName": {
              "type": "string",
              "description": "The name of the agent",
              "example": "Daniel Garrett"
            },
            "teamId": {
              "type": "string",
              "description": "The ID of the team.",
              "example": "fbf80248-b328-4c37-9ea5-4c2ec8b4d52c"
            },
            "teamName": {
              "type": "string",
              "description": "Name of the team to which agent belongs.",
              "example": "Collaboration"
            },
            "channels": {
              "type": "array",
              "description": "Channel-level statistics for the agent.",
              "items": {
                "type": "object",
                "properties": {
                  "channelType": {
                    "type": "string",
                    "description": "Channel Type",
                    "example": "chat"
                  },
                  "totalAssignedTasks": {
                    "type": "integer",
                    "description": "Number of tasks assigned within the channel during the agent session.",
                    "format": "int32",
                    "example": 3
                  },
                  "totalOfferedTasks": {
                    "type": "integer",
                    "description": "Number of offered tasks within this channel during the agent's session.",
                    "format": "int32",
                    "example": 3
                  },
                  "totalAcceptedTasks": {
                    "type": "integer",
                    "description": "Number of assigned tasks that were accepted by the agent.",
                    "format": "int32",
                    "example": 3
                  },
                  "totalRejectedTasks": {
                    "type": "integer",
                    "description": "Number of assigned tasks that were rejected by the agent.",
                    "format": "int32",
                    "example": 3
                  },
                  "totalTransferredTasks": {
                    "type": "integer",
                    "description": "Number of tasks that the agent transferred to another agent.",
                    "format": "int32",
                    "example": 2
                  },
                  "totalEngagedDuration": {
                    "type": "integer",
                    "description": "The amount of time the agent was engaged with a customer (in milliseconds).\nNote :-\n- Does not include wrap-up time and consult duration\n- Includes conferencing duration since the customer is involved",
                    "format": "int32",
                    "example": 40302
                  },
                  "totalHoldDuration": {
                    "type": "integer",
                    "description": "The amount of time for which the customer(s) was put on hold (in milliseconds).",
                    "format": "int64",
                    "example": 10198
                  },
                  "totalWrapUpDuration": {
                    "type": "integer",
                    "description": "The amount of time spent by the agent wrapping up customer interactions (in milliseconds).\ni.e Sum of all wrap-up time metric for a given agent",
                    "format": "int64",
                    "example": 3552
                  },
                  "totalAvailableTime": {
                    "type": "integer",
                    "description": "Duration of time(in milliseconds) outside of the idle time when an agent was available and handling contacts after logging in.",
                    "format": "int64",
                    "example": 234947
                  },
                  "totalUnAvailableTime": {
                    "type": "integer",
                    "description": "Amount of time the agent was unavailable (in milliseconds).",
                    "format": "int64",
                    "example": 22300
                  },
                  "averageHandledTime": {
                    "type": "number",
                    "description": "This is the average of the total handle time by an agent (in milliseconds)\ni.e avg(engagedDuration(connected state) + hold-duration  + wrap-up time)",
                    "format": "double",
                    "example": 22300
                  }
                },
                "description": "Statistics for a specific channel.",
                "$$ref": "#/components/schemas/ChannelResponse"
              }
            }
          },
          "description": "List of Agent Statistics records retrieved according to query parameters.",
          "$$ref": "#/components/schemas/OutAgentStatistics"
        }
      }
    },
    "description": "Response wrapper for agent statistics.",
    "$$ref": "#/components/schemas/AgentApiResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "List of operation errors.",
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "description": "Operation-level error detail.",
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "An object containing details about the error."
      }
    },
    "description": "Standard error response wrapper.",
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "List of operation errors.",
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "description": "Operation-level error detail.",
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "An object containing details about the error."
      }
    },
    "description": "Standard error response wrapper.",
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`403`** — Forbidden
- **`422`** — Unprocessable Entity
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "List of operation errors.",
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "description": "Operation-level error detail.",
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "An object containing details about the error."
      }
    },
    "description": "Standard error response wrapper.",
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`503`** — The service is currently unavailable to serve the requests

---

### 1.4 Agents: Login

**Endpoint:** `POST /v1/agents/login`

Allows the user to login to their desktop. It does not allow a duplicate login and sends an error message over websocket if an active session already exists. Requires the 'cjp:user' scope. When Licensed Administrator access is enabled for the organization, the access token must also contain at least one of the following roles: 'cjp.standard_agent', 'cjp.premium_agent', 'cjp.supervisor', 'cjp.admin', or 'id_full_admin'. A Licensed Administrator logging in with supervisor capabilities must have the 'cjp.admin' or 'id_full_admin' role, the 'cjp.premium_agent' role, and supervisor capabilities enabled. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Request Body Schema

```json
{
  "properties": {
    "dialNumber": {
      "description": "A dialNumber field contains the number to dial such as a route point or extension, maximum length 43 characters.",
      "type": "string",
      "example": "5678956899"
    },
    "teamId": {
      "description": "The unique ID representing a team of users. Leaving this field blank is valid for supervisor role but invalid for agent role, maximum length 36 characters.",
      "type": "string",
      "example": "5c8e24ff-a31a-422d-b7a7-b56c6739081d"
    },
    "isExtension": {
      "description": "It indicates if the dialNumber field is full number or extension. It is set to false by default.",
      "type": "boolean",
      "example": false
    },
    "roles": {
      "description": "It represents the current role of the user. The user can either be an ```agent``` or a ```supervisor```.",
      "type": "array",
      "items": {
        "type": "string"
      },
      "example": [
        "agent",
        "supervisor"
      ]
    },
    "deviceType": {
      "description": "It represents the way to differentiate type of login request (```AGENT_DN```, ```EXTENSION```, ```BROWSER```). Leaving this field is valid for supervisor role but invalid for agent role.",
      "type": "string",
      "example": "AGENT_DN"
    },
    "deviceId": {
      "description": "It is equal to dialNumber for AGENT_DN & EXTENSION deviceType and for BROWSER it is populated as webrtc-AgentUUID, maximum length 43 characters.",
      "type": "string",
      "example": "5678956899"
    }
  },
  "required": [
    "dialNumber",
    "roles"
  ],
  "type": "object",
  "description": "Request payload to log in an agent.",
  "$$ref": "#/components/schemas/LogInResourceRequest"
}
```

#### Responses

- **`202`** — The login request was accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 1.5 Agents: Logout

**Endpoint:** `PUT /v1/agents/logout`

Allows the user to logout from their Desktop. This API needs to be called once the WSS session has been successfully established. Self logout for an agent or supervisor requires the 'cjp:user' scope. 
Logout on behalf of another user is available to a supervisor with the 'cjp:user' scope and 'cjp.supervisor' role, or to an authorized administrator, help-desk user, or partner with the applicable role: 'id_full_admin', 'id_readonly_admin', 'cjp.admin', 'atlas-portal.partner.salesadmin', 'atlas-portal.partner.helpdesk', or 'atlas-portal.partner.provision_admin'. Partner and external-administrator requests must also be authorized for the managed organization and include the organization and agent identifiers. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Request Body Schema

```json
{
  "properties": {
    "logoutReason": {
      "description": "The reason for performing logout operation, maximum length 128 characters.",
      "type": "string",
      "example": "Logout initiated by user abcd@xyz.com"
    },
    "agentId": {
      "description": "Unique ID of the user who is being logged out, maximum length 36 characters.",
      "type": "string",
      "example": "faedfcc8-035a-41e3-ad53-ee9fad4ca286"
    }
  },
  "required": [
    "logoutReason"
  ],
  "type": "object",
  "description": "Request payload to log out an agent.",
  "$$ref": "#/components/schemas/LogOutResourceRequest"
}
```

#### Responses

- **`202`** — The logout request was accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 1.6 Agents: Reload

**Endpoint:** `POST /v1/agents/reload`

Requests restoration of the active agent session, including agent state and assigned interaction context. This asynchronous API returns `202 Accepted` when the request is accepted for processing; the restoration result is delivered over WebSocket. The success notification is selected by the API version persisted when the agent logged in, not by the reload endpoint version. A V1 login session receives `AgentReloginSuccess`, and a V2 login session receives `AgentChannelReloginSuccess`; therefore, either reload endpoint can result in either success notification. The active session remains on its login version until the agent logs out and starts a new session. See [AgentReloginSuccess](/docs/contact-control-apis#agentreloginsuccess) and [AgentChannelReloginSuccess](/docs/contact-control-apis#agentchannelreloginsuccess) in the Contact Control API Guide. Requires the 'cjp:user' scope for authorization.

#### Responses

- **`202`** — The reload request was accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 1.7 Agents: State Change

**Endpoint:** `PUT /v1/agents/session/state`

Allows the user to toggle between the Idle and Available states. Self state changes for an agent, supervisor or Licensed Administrator with agent capability enabled, require the 'cjp:user' scope and an active agent session. Cross-agent state changes require the 'cjp:user' scope and 'cjp.supervisor' role, and are limited to users in the supervisor's authorized teams when the 'Change Agent States' module is enabled. A Licensed Administrator can perform a cross-agent state change when Licensed Administrator access is enabled and the token contains the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role; the administrator must also have supervisor capabilities enabled and access to the target user's team. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Request Body Schema

```json
{
  "properties": {
    "state": {
      "description": "It represents the current state of the user. Can be set to ```Available``` or ```Idle```.",
      "type": "string",
      "example": "Available"
    },
    "auxCodeId": {
      "description": "Auxiliary Codes are status codes which an agent can select in Webex Contact Center Agent Desktop. They are of two types: ```Idle``` and ```Wrap-Up``` codes, and every agent profile must have one of each for the agent to use. Idle codes are used to explain an agent's unavailability to take customer contacts, such as during a lunch break or a meeting. Wrap-up codes indicate the result of customer contacts, such as successful resolution or escalation of the contact. Creating and managing auxiliary codes requires an administrator role and the appropriate cjp:config_write or cjp:config_read scopes, maximum length 36 characters.",
      "type": "string",
      "example": "AXUH3oN12eV-WekpnDpl"
    },
    "lastStateChangeReason": {
      "description": "It represents the reason of the last state change request, maximum length 128 characters.",
      "type": "string",
      "example": "Lunch"
    },
    "agentId": {
      "description": "User for which state change is initiated, maximum length 36 characters.",
      "type": "string",
      "example": "1a80ba23-194b-49af-9b93-074b3ecc852a"
    }
  },
  "required": [
    "state",
    "auxCodeId"
  ],
  "type": "object",
  "description": "Request payload to update an agent state.",
  "$$ref": "#/components/schemas/StateResourceRequest"
}
```

#### Responses

- **`202`** — The state change request was accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

## 2. Desktop: Call Monitoring

### 2.1 Call Monitoring: BargeIn Request

**Endpoint:** `POST /v1/monitor/{taskId}/bargeIn`

Creates a barge-in request to join a call that is already being monitored. Requires the 'cloud-contact-center:pod_conv' scope and either the 'cjp.supervisor' role with a supervisor profile or, when Licensed Administrator access is enabled, the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role and an administrator profile. When Licensed Administrator access is enabled, contact-center access and supervisor capabilities must also be enabled. The user profile must grant the Call Monitoring Barge In permission.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID representing the task that needs to be barged by the supervisor. |

#### Responses

- **`202`** — The bargeIn request was accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`412`** — Precondition Failed
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 2.2 Call Monitoring: Create Monitoring Request

**Endpoint:** `POST /v1/monitor`

**Status:** `DEPRECATED`

Creates a monitoring request for an ongoing call or the next successful inbound or outbound call. Requires the 'cloud-contact-center:pod_conv' scope and either the 'cjp.supervisor' role with a supervisor profile or, when Licensed Administrator access is enabled, the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role and an administrator profile. When Licensed Administrator access is enabled, contact-center access and supervisor capabilities must also be enabled. The applicable Call Monitoring profile permissions and resource access are required. When Continuous Scheduled Monitoring is enabled, ad hoc and continuous requests are rejected; use POST /v2/monitor/{taskId} for mid-call monitoring.

#### Request Body Schema

```json
{
  "required": [
    "id",
    "monitorType"
  ],
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "description": "The id represents the unique request id with which the Monitoring Request will be created, maximum length 36 characters.",
      "example": "3b7e6ad3-e5fe-4dd1-89a1-d7d952e29990"
    },
    "monitorType": {
      "type": "string",
      "description": " It represents the type of the monitoring request. Only allowed type is ```midcall```",
      "example": "midcall"
    },
    "taskId": {
      "type": "string",
      "format": "UUID",
      "description": "The unique ID representing the task that needs to be monitored. Mandatory for ```midcall``` type.",
      "example": "9ce62805-3931-44d3-a839-3004025f7e30"
    },
    "queueIds": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "If the call is routed to an agent and the agent is assigned to a queue, the queueId can be entered here to initiate a successful call monitoring request for that particular queue, maximum length of each queue is 36 characters and maximum number of queueIds 250.",
      "example": [
        "fbed39e1-4ed8-4179-828b-075e3788649c"
      ]
    },
    "teams": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "If the call is routed to an agent and the agent is assigned to a team, the teamId can be entered here to initiate a successful monitoring request for that particular team, maximum length of each team is 36 characters and maximum number of teams 100.",
      "example": [
        "510d198d-7aa7-4b75-a5ff-e61759f4f313"
      ]
    },
    "sites": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "If the call is routed to an agent and the agent is assigned to a site, the siteId can be entered here to initiate a successful monitoring request for that particular site, maximum length of each site is 36 characters and the maximum number of sites 20.",
      "example": [
        "67c5b4c8-9c78-4400-8148-8254dc550c49"
      ]
    },
    "agents": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Enter the agentId to monitor a particular agent to whom the call is being assigned, maximum length of each agent is 36 characters and the maximum number of agents is 500.",
      "example": [
        "fbed39e1-4ed8-4179-828b-075e3788649c"
      ]
    },
    "trackingId": {
      "type": "string",
      "format": "UUID",
      "description": "An unique id to keep a track of events occurring during the call",
      "example": "8bd52805-3931-44d3-a839-3004025f7e30"
    },
    "invisibleMode": {
      "type": "boolean",
      "description": "This allows the supervisor to obfuscate their details from Team Performance Widget panel. Set ```true``` inorder to activate this mode",
      "example": false
    }
  },
  "$$ref": "#/components/schemas/CallMonitoringRequest"
}
```

#### Responses

- **`202`** — The create request was accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`412`** — Precondition Failed
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 2.3 Call Monitoring: Delete Monitoring Request

**Endpoint:** `DELETE /v1/monitor/{requestId}`

Deletes a monitoring request. Requires the 'cloud-contact-center:pod_conv' scope and either the 'cjp.supervisor' role with a supervisor profile or, when Licensed Administrator access is enabled, the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role and an administrator profile. When Licensed Administrator access is enabled, contact-center access and supervisor capabilities must also be enabled. The user profile must grant access to the Call Monitoring module. This operation is unavailable when Continuous Scheduled Monitoring is enabled.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `requestId` | `path` | `string` | Yes | The id with which the monitoring request has been created. |

#### Responses

- **`202`** — The delete request was accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`412`** — Precondition Failed
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 2.4 Call Monitoring: End Monitoring Request

**Endpoint:** `POST /v1/monitor/{taskId}/end`

Ends an ongoing monitoring session. Requires the 'cloud-contact-center:pod_conv' scope and either the 'cjp.supervisor' role with a supervisor profile or, when Licensed Administrator access is enabled, the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role and an administrator profile. When Licensed Administrator access is enabled, contact-center access and supervisor capabilities must also be enabled. The user profile must grant access to the Call Monitoring module.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that needs to end. |

#### Responses

- **`202`** — The end request was accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`412`** — Precondition Failed
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 2.5 Call Monitoring: Fetch Monitoring Sessions

**Endpoint:** `GET /v1/monitor/sessions`

Fetches all active monitoring subscriptions for the requesting user. Requires the 'cloud-contact-center:pod_read' scope and either the 'cjp.supervisor' role with a supervisor profile or, when Licensed Administrator access is enabled, the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role and an administrator profile. When Licensed Administrator access is enabled, contact-center access and supervisor capabilities must also be enabled. The user profile must grant access to the Call Monitoring module. This operation is unavailable when Continuous Scheduled Monitoring is enabled; use realtime data for active monitoring sessions in that mode.

#### Responses

- **`202`** — The fetch session request was accepted for processing.
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`412`** — Precondition Failed
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 2.6 Call Monitoring: Hold Monitoring Request

**Endpoint:** `POST /v1/monitor/{taskId}/hold`

Places the monitoring session for a call on hold. Requires the 'cloud-contact-center:pod_conv' scope and either the 'cjp.supervisor' role with a supervisor profile or, when Licensed Administrator access is enabled, the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role and an administrator profile. When Licensed Administrator access is enabled, contact-center access and supervisor capabilities must also be enabled. The user profile must grant access to the Call Monitoring module.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID representing the task that needs to be held. |

#### Responses

- **`202`** — The hold request was accepted for processing.
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`412`** — Precondition Failed
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 2.7 Call Monitoring: Unhold Monitoring Request

**Endpoint:** `POST /v1/monitor/{taskId}/unhold`

Resumes a monitoring session that is on hold. Requires the 'cloud-contact-center:pod_conv' scope and either the 'cjp.supervisor' role with a supervisor profile or, when Licensed Administrator access is enabled, the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role and an administrator profile. When Licensed Administrator access is enabled, contact-center access and supervisor capabilities must also be enabled. The user profile must grant access to the Call Monitoring module.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID representing the task that needs to be resumed and was on hold already. |

#### Responses

- **`202`** — The resume request was accepted for processing.
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`412`** — Precondition Failed
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 2.8 Call Monitoring: Whisper Coach Request

**Endpoint:** `POST /v1/monitor/{interactionId}/coach`

Creates a Whisper Coach request to coach an agent on a call that is already being monitored. Requires the 'cloud-contact-center:pod_conv' scope and either the 'cjp.supervisor' role with a supervisor profile or, when Licensed Administrator access is enabled, the 'cjp.admin' or 'id_full_admin' role together with the 'cjp.premium_agent' role and an administrator profile. When Licensed Administrator access is enabled, contact-center access and supervisor capabilities must also be enabled. The user profile must grant Call Monitoring edit access and the Whisper Coach permission, and Whisper Coach must be enabled for the organization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `interactionId` | `path` | `string` | Yes | The unique ID representing the monitored interaction that the supervisor needs to coach. |

#### Responses

- **`202`** — The Whisper Coach request was accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request - feature unavailable, non-supervisor, or insufficient Whisper Coach permissions
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

## 3. Desktop: Callback Schedule

### 3.1 Callback Schedule: Delete scheduled callback by Id

**Endpoint:** `DELETE /v1/callbacks/organization/{orgId}/scheduled-callback/{id}`

Delete an existing scheduled callback by Id, those whose scheduled trigger time has already passed cannot be deleted. Requires 'cjp:user' scope for authorization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | The organization ID for which the callback is being scheduled. This should be a valid UUID. |
| `id` | `path` | `string` | Yes | The id with which the Scheduled Callback has been created. |

#### Responses

- **`204`** — The request was successfully deleted.
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`404`** — Not Found
- **`429`** — Too Many Requests
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 3.2 Callback Schedule: Get scheduled callback by Id

**Endpoint:** `GET /v1/callbacks/organization/{orgId}/scheduled-callback/{id}`

Retrieve an existing scheduled callback by Id, excluding those whose scheduled trigger time has already passed. Requires 'cjp:user' scope for authorization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | The organization ID for which the callback is being scheduled. This should be a valid UUID. |
| `id` | `path` | `string` | Yes | The id with which the Scheduled Callback has been created. |

#### Responses

- **`200`** — The request was successfully processed.
  ```json
  {
    "type": "object",
    "properties": {
      "id": {
        "type": "string",
        "format": "uuid",
        "description": "Unique identifier for the scheduled callback.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "customerName": {
        "type": "string",
        "description": "Name of the customer requesting the callback.",
        "example": "John Doe"
      },
      "callbackNumber": {
        "type": "string",
        "description": "Phone number provided for the callback.",
        "example": "+1234567890"
      },
      "timezone": {
        "type": "string",
        "description": "Timezone in which the callback is scheduled.",
        "example": "America/New_York"
      },
      "scheduleDate": {
        "type": "string",
        "format": "date",
        "description": "Date for the callback in ISO format (YYYY-MM-DD).",
        "example": "2025-04-08"
      },
      "startTime": {
        "type": "string",
        "format": "time",
        "description": "Scheduled start time in ISO 8601 format (HH:mm:ss), local to the specified timezone.",
        "example": "14:30:00"
      },
      "endTime": {
        "type": "string",
        "format": "time",
        "description": "Scheduled end time in ISO 8601 format (HH:mm:ss), local to the specified timezone.",
        "example": "15:30:00"
      },
      "queueId": {
        "type": "string",
        "description": "Identifier for the queue to route the callback request.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "callbackReason": {
        "type": "string",
        "description": "Reason provided for the callback request.",
        "example": "Customer requested a follow-up."
      },
      "sourceInteraction": {
        "type": "string",
        "format": "uuid",
        "description": "UUID of the source interaction.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "callbackOrigin": {
        "type": "string",
        "description": "Origin of the callback request, such as 'livecall' or 'api'.",
        "example": "api"
      },
      "createdTimestamp": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the callback was created.",
        "example": 1672531199000
      },
      "lastUpdatedTimestamp": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the callback was last updated.",
        "example": 1672531199000
      },
      "assigneeAgent": {
        "type": "string",
        "format": "uuid",
        "description": "The unique identifier of the agent assigned to handle the callback.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "assignedTime": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the assigneeAgent was last updated.",
        "example": 1672531199000
      },
      "orgId": {
        "type": "string",
        "format": "uuid",
        "description": "Unique identifier for the organization.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      }
    },
    "required": [
      "id",
      "customerName",
      "callbackNumber",
      "timezone",
      "scheduleDate",
      "startTime",
      "endTime",
      "queueId",
      "callbackOrigin",
      "createdTimestamp",
      "lastUpdatedTimestamp",
      "orgId"
    ],
    "$$ref": "#/components/schemas/CallbackSchedule"
  }
  ```
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`404`** — Not Found
- **`429`** — Too Many Requests
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 3.3 Callback Schedule: Get scheduled callbacks

**Endpoint:** `GET /v1/callbacks/organization/{orgId}/scheduled-callback`

Allows the user to list scheduled callbacks for a given customer number or assignee agent, excluding those whose scheduled trigger time has already passed. Requires 'cjp:user' scope for authorization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | The organization ID for which the callback is being scheduled. This should be a valid UUID. |
| `callbackNumber` | `query` | `string` | No | The callback customer number to filter the scheduled callbacks. Only an exact match will yield the result. Allows an optional country code followed by digits (0-9) and the special characters: space, hyphen -, parentheses ( and ), and period ., ensuring the total length is between 7 and 15 characters. |
| `assigneeAgent` | `query` | `string` | No | The unique identifier of the agent assigned to handle the callback. Must be in UUID format. This parameter is optional, but at least one of assigneeAgent or callbackNumber must be provided. |
| `page` | `query` | `integer` | No | The page number to retrieve. |
| `pageSize` | `query` | `integer` | No | The number of items per page. |
| `sortBy` | `query` | `string` | No | The field to sort the results by. If `sortBy` is set to `assignedTime`, the `assigneeAgent` parameter must also be provided. |
| `sortOrder` | `query` | `string` | No | The order to sort the results in. |

#### Responses

- **`200`** — The get scheduled callback request was successfully processed.
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "orgId": {
            "type": "string",
            "format": "uuid",
            "description": "Unique identifier for the organization.",
            "example": "123e4567-e89b-12d3-a456-426614174000"
          },
          "page": {
            "type": "integer",
            "description": "Current page number.",
            "example": 1
          },
          "pageSize": {
            "type": "integer",
            "description": "Number of items per page.",
            "example": 10
          },
          "totalPages": {
            "type": "integer",
            "description": "Total number of pages.",
            "example": 5
          },
          "totalRecords": {
            "type": "integer",
            "description": "Total number of items.",
            "example": 50
          },
          "links": {
            "type": "object",
            "properties": {
              "self": {
                "type": "string",
                "description": "Link to the current page.",
                "example": "/v1/callbacks/organization/${orgId}/scheduled-callback?page=1&pageSize=10"
              },
              "first": {
                "type": "string",
                "description": "Link to the first page.",
                "example": "/v1/callbacks/organization/${orgId}/scheduled-callback?page=0&pageSize=10"
              },
              "last": {
                "type": "string",
                "description": "Link to the last page.",
                "example": "/v1/callbacks/organization/${orgId}/scheduled-callback?page=4&pageSize=10"
              },
              "next": {
                "type": "string",
                "description": "Link to the next page.",
                "example": "/v1/callbacks/organization/${orgId}/scheduled-callback?page=2&pageSize=10"
              },
              "prev": {
                "type": "string",
                "description": "Link to the previous page.",
                "example": "/v1/callbacks/organization/${orgId}/scheduled-callback?page=0&pageSize=10"
              }
            },
            "required": [
              "self"
            ],
            "$$ref": "#/components/schemas/PaginationLinks"
          }
        },
        "required": [
          "orgId",
          "page",
          "pageSize",
          "totalPages",
          "totalRecords",
          "links"
        ],
        "$$ref": "#/components/schemas/CallbackScheduleMetadata"
      },
      "data": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "format": "uuid",
              "description": "Unique identifier for the scheduled callback.",
              "example": "123e4567-e89b-12d3-a456-426614174000"
            },
            "customerName": {
              "type": "string",
              "description": "Name of the customer requesting the callback.",
              "example": "John Doe"
            },
            "callbackNumber": {
              "type": "string",
              "description": "Phone number provided for the callback.",
              "example": "+1234567890"
            },
            "timezone": {
              "type": "string",
              "description": "Timezone in which the callback is scheduled.",
              "example": "America/New_York"
            },
            "scheduleDate": {
              "type": "string",
              "format": "date",
              "description": "Date for the callback in ISO format (YYYY-MM-DD).",
              "example": "2025-04-08"
            },
            "startTime": {
              "type": "string",
              "format": "time",
              "description": "Scheduled start time in ISO 8601 format (HH:mm:ss), local to the specified timezone.",
              "example": "14:30:00"
            },
            "endTime": {
              "type": "string",
              "format": "time",
              "description": "Scheduled end time in ISO 8601 format (HH:mm:ss), local to the specified timezone.",
              "example": "15:30:00"
            },
            "queueId": {
              "type": "string",
              "description": "Identifier for the queue to route the callback request.",
              "example": "123e4567-e89b-12d3-a456-426614174000"
            },
            "callbackReason": {
              "type": "string",
              "description": "Reason provided for the callback request.",
              "example": "Customer requested a follow-up."
            },
            "sourceInteraction": {
              "type": "string",
              "format": "uuid",
              "description": "UUID of the source interaction.",
              "example": "123e4567-e89b-12d3-a456-426614174000"
            },
            "callbackOrigin": {
              "type": "string",
              "description": "Origin of the callback request, such as 'livecall' or 'api'.",
              "example": "api"
            },
            "createdTimestamp": {
              "type": "integer",
              "format": "int64",
              "description": "Unix timestamp in milliseconds when the callback was created.",
              "example": 1672531199000
            },
            "lastUpdatedTimestamp": {
              "type": "integer",
              "format": "int64",
              "description": "Unix timestamp in milliseconds when the callback was last updated.",
              "example": 1672531199000
            },
            "assigneeAgent": {
              "type": "string",
              "format": "uuid",
              "description": "The unique identifier of the agent assigned to handle the callback.",
              "example": "123e4567-e89b-12d3-a456-426614174000"
            },
            "assignedTime": {
              "type": "integer",
              "format": "int64",
              "description": "Unix timestamp in milliseconds when the assigneeAgent was last updated.",
              "example": 1672531199000
            },
            "orgId": {
              "type": "string",
              "format": "uuid",
              "description": "Unique identifier for the organization.",
              "example": "123e4567-e89b-12d3-a456-426614174000"
            }
          },
          "required": [
            "id",
            "customerName",
            "callbackNumber",
            "timezone",
            "scheduleDate",
            "startTime",
            "endTime",
            "queueId",
            "callbackOrigin",
            "createdTimestamp",
            "lastUpdatedTimestamp",
            "orgId"
          ],
          "$$ref": "#/components/schemas/CallbackSchedule"
        }
      }
    },
    "$$ref": "#/components/schemas/CallbackSchedulesResponse"
  }
  ```
- **`400`** — Bad Request: Validation error. This can occur in the following cases:
- Both `assigneeAgent` and `callbackNumber` are missing.
- `assigneeAgent` is not in UUID format.
- `sortBy` is set to `assignedTime` but `assigneeAgent` is not provided.
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`429`** — Too Many Requests
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 3.4 Callback Schedule: Schedule a Callback

**Endpoint:** `POST /v1/callbacks/organization/{orgId}/scheduled-callback`

Creates a new callback request for a customer. Authorization requires the cjp:user scope. The callback default endpoint (EP) and default ANI must be configured as mandatory settings to successfully make API calls.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | The organization ID for which the callback is being scheduled. This should be a valid UUID. |

#### Request Body Schema

```json
{
  "required": [
    "customerName",
    "callbackNumber",
    "timezone",
    "scheduleDate",
    "startTime",
    "endTime",
    "queueId"
  ],
  "type": "object",
  "properties": {
    "customerName": {
      "type": "string",
      "description": "Name of the Customer for which callback has to be scheduled. Max customer name length should be 250 character",
      "example": "John Doe"
    },
    "callbackNumber": {
      "type": "string",
      "description": "Customer's phone number for the callback. Allows an optional country code followed by digits (0-9) and the special characters: space, hyphen -, parentheses ( and ), and period ., ensuring the total length is between 7 and 15 characters.",
      "example": "+12(345)67-890"
    },
    "timezone": {
      "type": "string",
      "description": "Valid IANA timezone name",
      "example": "America/New_York"
    },
    "scheduleDate": {
      "type": "string",
      "format": "date",
      "description": "Scheduled date in ISO-8601 (YYYY-MM-DD) format. This must be a valid date in local time zone and within 31 days from current date",
      "example": "2025-03-28"
    },
    "startTime": {
      "type": "string",
      "format": "time",
      "description": "Scheduled start time in ISO-8601 (HH:mm:ss) format. Start time must be at least 30 minutes in the future from current time.",
      "example": "17:45:15"
    },
    "endTime": {
      "type": "string",
      "format": "time",
      "description": "Scheduled end time in ISO-8601 (HH:mm:ss) format. End time must be at least 30 minutes after the startTime and must not exceed 8 hours after startTime.",
      "example": "16:50:55"
    },
    "queueId": {
      "type": "string",
      "description": "Unique identifier for the queue to which the callback is associated.",
      "example": "123e4567-e89b-12d3-a456-426614174000"
    },
    "callbackReason": {
      "type": "string",
      "description": "Reason for the callback request. This is optional and can be used to provide additional context.",
      "example": "Credit Card Issue"
    },
    "sourceInteraction": {
      "type": "string",
      "format": "uuid",
      "description": "Source interaction ID for the callback. This is optional and can be used to link the callback to a specific interaction. This should be a valid UUID.",
      "example": "123e4567-e89b-12d3-a456-426614174000"
    },
    "assigneeAgent": {
      "type": "string",
      "format": "uuid",
      "description": "The unique identifier of the specific agent (CI userId), who should be assigned to handle the callback. This field is optional and is primarily used for personal callbacks.",
      "example": "123e4567-e89b-12d3-a456-426614174000"
    }
  },
  "$$ref": "#/components/schemas/ScheduleCallbackRequest"
}
```

#### Responses

- **`201`** — Callback successfully scheduled.
  ```json
  {
    "type": "object",
    "properties": {
      "id": {
        "type": "string",
        "format": "uuid",
        "description": "Unique identifier for the scheduled callback.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "customerName": {
        "type": "string",
        "description": "Name of the customer requesting the callback.",
        "example": "John Doe"
      },
      "callbackNumber": {
        "type": "string",
        "description": "Phone number provided for the callback.",
        "example": "+1234567890"
      },
      "timezone": {
        "type": "string",
        "description": "Timezone in which the callback is scheduled.",
        "example": "America/New_York"
      },
      "scheduleDate": {
        "type": "string",
        "format": "date",
        "description": "Date for the callback in ISO format (YYYY-MM-DD).",
        "example": "2025-04-08"
      },
      "startTime": {
        "type": "string",
        "format": "time",
        "description": "Scheduled start time in ISO 8601 format (HH:mm:ss), local to the specified timezone.",
        "example": "14:30:00"
      },
      "endTime": {
        "type": "string",
        "format": "time",
        "description": "Scheduled end time in ISO 8601 format (HH:mm:ss), local to the specified timezone.",
        "example": "15:30:00"
      },
      "queueId": {
        "type": "string",
        "description": "Identifier for the queue to route the callback request.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "callbackReason": {
        "type": "string",
        "description": "Reason provided for the callback request.",
        "example": "Customer requested a follow-up."
      },
      "sourceInteraction": {
        "type": "string",
        "format": "uuid",
        "description": "UUID of the source interaction.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "callbackOrigin": {
        "type": "string",
        "description": "Origin of the callback request, such as 'livecall' or 'api'.",
        "example": "api"
      },
      "createdTimestamp": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the callback was created.",
        "example": 1672531199000
      },
      "lastUpdatedTimestamp": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the callback was last updated.",
        "example": 1672531199000
      },
      "assigneeAgent": {
        "type": "string",
        "format": "uuid",
        "description": "The unique identifier of the agent assigned to handle the callback.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "assignedTime": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the assigneeAgent was last updated.",
        "example": 1672531199000
      },
      "orgId": {
        "type": "string",
        "format": "uuid",
        "description": "Unique identifier for the organization.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      }
    },
    "required": [
      "id",
      "customerName",
      "callbackNumber",
      "timezone",
      "scheduleDate",
      "startTime",
      "endTime",
      "queueId",
      "callbackOrigin",
      "createdTimestamp",
      "lastUpdatedTimestamp",
      "orgId"
    ],
    "$$ref": "#/components/schemas/CallbackSchedule"
  }
  ```
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`429`** — Too Many Requests
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 3.5 Callback Schedule: Update scheduled callback by Id

**Endpoint:** `PUT /v1/callbacks/organization/{orgId}/scheduled-callback/{id}`

Update an existing scheduled callback by Id,those whose scheduled trigger time has already passed cannot be updated. Requires 'cjp:user' scope for authorization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | The organization ID for which the callback is being scheduled. This should be a valid UUID. |
| `id` | `path` | `string` | Yes | The id with which the Scheduled Callback has been created. |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "format": "uuid",
      "description": "Unique identifier for the scheduled callback.",
      "example": "123e4567-e89b-12d3-a456-426614174000"
    },
    "customerName": {
      "type": "string",
      "description": "Name of the Customer for which callback has to be scheduled. Max customer name length should be 250 character",
      "example": "John Doe"
    },
    "callbackNumber": {
      "type": "string",
      "description": "Customer's phone number for the callback. Allows an optional country code followed by digits (0-9) and the special characters: space, hyphen -, parentheses ( and ), and period ., ensuring the total length is between 7 and 15 characters.",
      "example": "+12(345)67-890"
    },
    "timezone": {
      "type": "string",
      "description": "Valid IANA timezone name",
      "example": "America/New_York"
    },
    "scheduleDate": {
      "type": "string",
      "format": "date",
      "description": "Scheduled date in ISO-8601 (YYYY-MM-DD) format. This must be a valid date in local time zone and within 31 days from current date",
      "example": "2025-03-28"
    },
    "startTime": {
      "type": "string",
      "format": "time",
      "description": "Scheduled start time in ISO-8601 (HH:mm:ss) format. Start time must be at least 30 minutes in the future from current time.",
      "example": "17:45:15"
    },
    "endTime": {
      "type": "string",
      "format": "time",
      "description": "Scheduled end time in ISO-8601 (HH:mm:ss) format. End time must be at least 30 minutes after the startTime and must not exceed 8 hours after startTime.",
      "example": "16:50:55"
    },
    "queueId": {
      "type": "string",
      "description": "Unique identifier for the queue to which the callback is associated.",
      "example": "123e4567-e89b-12d3-a456-426614174000"
    },
    "callbackReason": {
      "type": "string",
      "description": "Reason for the callback request. This is optional and can be used to provide additional context.",
      "example": "Credit Card Issue"
    },
    "sourceInteraction": {
      "type": "string",
      "format": "uuid",
      "description": "Source interaction ID for the callback. This is optional and can be used to link the callback to a specific interaction. This should be a valid UUID.",
      "example": "123e4567-e89b-12d3-a456-426614174000"
    },
    "assigneeAgent": {
      "type": "string",
      "format": "uuid",
      "description": "The unique identifier of the specific agent (CI userId), who should be assigned to handle the callback. This field is optional and is primarily used for personal callbacks.",
      "example": "123e4567-e89b-12d3-a456-426614174000"
    }
  },
  "required": [
    "id",
    "customerName",
    "callbackNumber",
    "timezone",
    "scheduleDate",
    "startTime",
    "endTime",
    "queueId"
  ],
  "$$ref": "#/components/schemas/CallbackScheduleUpdateRequest"
}
```

#### Responses

- **`200`** — The request was successfully updated.
  ```json
  {
    "type": "object",
    "properties": {
      "id": {
        "type": "string",
        "format": "uuid",
        "description": "Unique identifier for the scheduled callback.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "customerName": {
        "type": "string",
        "description": "Name of the customer requesting the callback.",
        "example": "John Doe"
      },
      "callbackNumber": {
        "type": "string",
        "description": "Phone number provided for the callback.",
        "example": "+1234567890"
      },
      "timezone": {
        "type": "string",
        "description": "Timezone in which the callback is scheduled.",
        "example": "America/New_York"
      },
      "scheduleDate": {
        "type": "string",
        "format": "date",
        "description": "Date for the callback in ISO format (YYYY-MM-DD).",
        "example": "2025-04-08"
      },
      "startTime": {
        "type": "string",
        "format": "time",
        "description": "Scheduled start time in ISO 8601 format (HH:mm:ss), local to the specified timezone.",
        "example": "14:30:00"
      },
      "endTime": {
        "type": "string",
        "format": "time",
        "description": "Scheduled end time in ISO 8601 format (HH:mm:ss), local to the specified timezone.",
        "example": "15:30:00"
      },
      "queueId": {
        "type": "string",
        "description": "Identifier for the queue to route the callback request.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "callbackReason": {
        "type": "string",
        "description": "Reason provided for the callback request.",
        "example": "Customer requested a follow-up."
      },
      "sourceInteraction": {
        "type": "string",
        "format": "uuid",
        "description": "UUID of the source interaction.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "callbackOrigin": {
        "type": "string",
        "description": "Origin of the callback request, such as 'livecall' or 'api'.",
        "example": "api"
      },
      "createdTimestamp": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the callback was created.",
        "example": 1672531199000
      },
      "lastUpdatedTimestamp": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the callback was last updated.",
        "example": 1672531199000
      },
      "assigneeAgent": {
        "type": "string",
        "format": "uuid",
        "description": "The unique identifier of the agent assigned to handle the callback.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      },
      "assignedTime": {
        "type": "integer",
        "format": "int64",
        "description": "Unix timestamp in milliseconds when the assigneeAgent was last updated.",
        "example": 1672531199000
      },
      "orgId": {
        "type": "string",
        "format": "uuid",
        "description": "Unique identifier for the organization.",
        "example": "123e4567-e89b-12d3-a456-426614174000"
      }
    },
    "required": [
      "id",
      "customerName",
      "callbackNumber",
      "timezone",
      "scheduleDate",
      "startTime",
      "endTime",
      "queueId",
      "callbackOrigin",
      "createdTimestamp",
      "lastUpdatedTimestamp",
      "orgId"
    ],
    "$$ref": "#/components/schemas/CallbackSchedule"
  }
  ```
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`404`** — Not Found
- **`429`** — Too Many Requests
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

## 4. Desktop: Tasks Call Control

### 4.1 Tasks Call Control: Accept Preview Task

**Endpoint:** `POST /v1/dialer/campaign/{campaignId}/preview-task/{taskId}/accept`

API to accept the preview campaign task offered to the agent.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |
| `campaignId` | `path` | `string` | Yes | The unique ID represents the campaign that the user is currently working on. |

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Invalid or absent authorization header
- **`403`** — Invalid OAuth 2.0 Bearer Token
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.2 Tasks Call Control: Accept Task

**Endpoint:** `POST /v1/tasks/{taskId}/accept`

Access this endpoint when the user has to accept either an inbound or an outbound requests. The request can be social, a chat or an email. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.3 Tasks Call Control: Append Task Message

**Endpoint:** `POST /v2/tasks/{taskId}/messages`

Appends an inbound Custom Messaging message or updates Work Item metadata for an existing task. Use this API after the initial task has been created through Create Task. Inbound message appends require an access token from a Service App authorized for the customer organization. The token must include the `cjp:task_write` OAuth scope.

On success, returns a `202` response containing the append event identifier as `data.id`. Partners can use this identifier to correlate subsequent webhook delivery for the appended message.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | UUID of the existing task to which the message will be appended. |

#### Request Body Schema

Request body to append a message to an existing `workItem` or `customMessaging` task.

```json
{
  "description": "Request body to append an inbound message to an existing `workItem` or `customMessaging` task.",
  "oneOf": [
    {
      "title": "Work Item",
      "type": "object",
      "description": "Request body to append an inbound `workItem` message to an existing task.",
      "required": [
        "channelProperties"
      ],
      "properties": {
        "channelProperties": {
          "type": "object",
          "description": "Channel properties for a Work Item metadata update.",
          "required": [
            "channelType",
            "channel",
            "message"
          ],
          "properties": {
            "channelType": {
              "type": "string",
              "enum": [
                "workItem"
              ],
              "description": "Channel type for this request. Must be `workItem`.",
              "example": "workItem"
            },
            "channel": {
              "type": "string",
              "description": "Identifier of the configured workItem channel in the organization. Required for `workItem` requests.",
              "example": "custom-channel-name"
            },
            "message": {
              "title": "Message",
              "type": "object",
              "description": "Work item message payload.",
              "required": [
                "type",
                "direction",
                "workItemData",
                "timestampEpoch"
              ],
              "properties": {
                "type": {
                  "type": "string",
                  "enum": [
                    "work-item-form"
                  ],
                  "description": "Message type. Must be `work-item-form`.",
                  "example": "work-item-form"
                },
                "direction": {
                  "type": "string",
                  "enum": [
                    "inbound"
                  ],
                  "description": "Direction of the message. Must be lowercase `inbound`.",
                  "example": "inbound"
                },
                "aliasId": {
                  "type": "string",
                  "nullable": true,
                  "description": "Optional partner-assigned message identifier. May be a UUID or another string. If omitted, null or empty, the platform generates a message alias.",
                  "example": "msg-001"
                },
                "workItemData": {
                  "type": "object",
                  "description": "Structured key-value payload for the work item form. In the developer portal, use the **Request Body (JSON)** tab to enter or edit `channelProperties.message.workItemData` as a JSON object within the complete request body. Maximum 50 entries; keys up to 100 UTF-8 bytes, values up to 1024 UTF-8 bytes. For updates, include at least one field defined in the Work Item asset schema and send only changed fields. Unchanged required fields need not be repeated; an included required field must have a nonempty string value.",
                  "maxProperties": 50,
                  "additionalProperties": {
                    "type": "string"
                  },
                  "example": {
                    "name": "customer name",
                    "email": "customer@domain.com"
                  }
                },
                "timestampEpoch": {
                  "type": "integer",
                  "format": "int64",
                  "description": "Unix epoch timestamp in milliseconds representing when the work item was originated.",
                  "example": 1732786800000
                }
              },
              "$$ref": "#/components/schemas/WorkItemForm"
            }
          },
          "title": "channelProperties",
          "$$ref": "#/components/schemas/WorkItemAppendChannelProperties"
        }
      },
      "$$ref": "#/components/schemas/WorkItemAppendTaskRequest"
    },
    {
      "title": "Custom Messaging",
      "type": "object",
      "description": "Request body to append an inbound `customMessaging` message to an existing task.",
      "required": [
        "channelProperties"
      ],
      "properties": {
        "channelProperties": {
          "type": "object",
          "description": "Custom Messaging channel properties. Use `message.type` to select `text` or `text-with-attachments`. The channel type and channel must match those used to create the task. The compact UTF-8 channelProperties object must not exceed 900,000 bytes. Configured channel messaging policies also apply.",
          "required": [
            "channelType",
            "channel",
            "message"
          ],
          "properties": {
            "channelType": {
              "type": "string",
              "enum": [
                "customMessaging"
              ],
              "description": "Channel type for this request. Must be `customMessaging`.",
              "example": "customMessaging"
            },
            "channel": {
              "type": "string",
              "description": "Identifier of the configured custom messaging channel in the organization. Required for `customMessaging` requests.",
              "example": "custom-channel-name"
            },
            "message": {
              "title": "Message",
              "description": "Custom Messaging message payload. The `type` field selects `text` or `text-with-attachments`.",
              "oneOf": [
                {
                  "title": "Text",
                  "type": "object",
                  "additionalProperties": false,
                  "description": "Text-only message payload for `customMessaging` tasks. Used when `message.type` is `text`. The attachments field is not supported for this type.",
                  "required": [
                    "type",
                    "direction",
                    "text",
                    "timestampEpoch"
                  ],
                  "properties": {
                    "type": {
                      "type": "string",
                      "enum": [
                        "text"
                      ],
                      "description": "Message type. Must be `text`.",
                      "example": "text"
                    },
                    "direction": {
                      "type": "string",
                      "enum": [
                        "inbound"
                      ],
                      "description": "Direction of the message. Must be lowercase `inbound`.",
                      "example": "inbound"
                    },
                    "aliasId": {
                      "type": "string",
                      "nullable": true,
                      "description": "Optional partner-assigned message identifier. May be a UUID or another string. If omitted, null or empty, the platform generates a message alias.",
                      "example": "123e4567-e89b-12d3-a456-426614174000"
                    },
                    "text": {
                      "type": "string",
                      "description": "Message text content. Must contain non-whitespace characters. Maximum 20,000 characters.",
                      "maxLength": 20000,
                      "example": "Hello, I need help with my order."
                    },
                    "timestampEpoch": {
                      "type": "integer",
                      "format": "int64",
                      "description": "Unix epoch timestamp in milliseconds representing when the message was originated.",
                      "example": 1732786800000
                    }
                  },
                  "$$ref": "#/components/schemas/TextMessage"
                },
                {
                  "title": "Text with attachments",
                  "type": "object",
                  "description": "Message payload for `customMessaging` tasks when `message.type` is `text-with-attachments`. Either text must contain non-whitespace characters or at least one attachment must be provided.",
                  "required": [
                    "type",
                    "direction",
                    "text",
                    "attachments",
                    "timestampEpoch"
                  ],
                  "properties": {
                    "type": {
                      "type": "string",
                      "enum": [
                        "text-with-attachments"
                      ],
                      "description": "Message type. Must be `text-with-attachments`.",
                      "example": "text-with-attachments"
                    },
                    "direction": {
                      "type": "string",
                      "enum": [
                        "inbound"
                      ],
                      "description": "Direction of the message. Must be lowercase `inbound`.",
                      "example": "inbound"
                    },
                    "aliasId": {
                      "type": "string",
                      "nullable": true,
                      "description": "Optional partner-assigned message identifier. May be a UUID or another string. If omitted, null or empty, the platform generates a message alias.",
                      "example": "123e4567-e89b-12d3-a456-426614174001"
                    },
                    "text": {
                      "type": "string",
                      "description": "The `text` field must be present as a string. For an attachment-only message, use the **Request Body (JSON)** tab to set `text` to `\"\"` and include at least one attachment. When `attachments` is `[]`, provide text containing non-whitespace characters. Maximum 20,000 characters.",
                      "maxLength": 20000,
                      "example": "Please see the attached screenshot."
                    },
                    "attachments": {
                      "type": "array",
                      "description": "List of file attachments. Maximum 5 items. Must always be present; can be `[]` when `text` is non-empty, but must contain at least one item when `text` is empty.",
                      "maxItems": 5,
                      "items": {
                        "type": "object",
                        "description": "File attachment for a `customMessaging` message.",
                        "required": [
                          "fileName",
                          "url"
                        ],
                        "properties": {
                          "fileName": {
                            "type": "string",
                            "description": "Name of the file, including its extension.",
                            "example": "screenshot.png"
                          },
                          "mimeType": {
                            "type": "string",
                            "nullable": true,
                            "description": "Optional MIME type of the file in `type/subtype` format (e.g. `image/png`, `application/pdf`).",
                            "example": "image/png"
                          },
                          "url": {
                            "type": "string",
                            "description": "HTTPS URL of the file, accessible to Webex Contact Center for retrieval. Must use HTTPS. Maximum 2,000 characters. Note: per-file size limits and allowed MIME types are configured per channel in Control Hub \u2014 violations are not returned as API errors but surface asynchronously as `task-message:append-failed` webhook events.",
                            "maxLength": 2000,
                            "example": "https://cdn.example.com/files/screenshot.png"
                          }
                        },
                        "$$ref": "#/components/schemas/Attachment"
                      },
                      "example": [
                        {
                          "fileName": "screenshot.png",
                          "mimeType": "image/png",
                          "url": "https://example.com/files/screenshot.png"
                        }
                      ]
                    },
                    "timestampEpoch": {
                      "type": "integer",
                      "format": "int64",
                      "description": "Unix epoch timestamp in milliseconds representing when the message was originated.",
                      "example": 1732786800000
                    }
                  },
                  "$$ref": "#/components/schemas/TextWithAttachment"
                }
              ],
              "discriminator": {
                "propertyName": "type",
                "mapping": {
                  "text": "#/components/schemas/TextMessage",
                  "text-with-attachments": "#/components/schemas/TextWithAttachment"
                }
              }
            }
          },
          "example": {
            "channelType": "customMessaging",
            "channel": "custom-channel-name",
            "message": {
              "type": "text",
              "direction": "inbound",
              "aliasId": "123e4567-e89b-12d3-a456-426614174000",
              "text": "Hello, I need help with my order.",
              "timestampEpoch": 1732786800000
            }
          },
          "title": "channelProperties",
          "$$ref": "#/components/schemas/CustomMessagingAppendChannelProperties"
        }
      },
      "$$ref": "#/components/schemas/CustomMessageAppendTaskRequest"
    }
  ],
  "$$ref": "#/components/schemas/TaskMessageRequest"
}
```

#### Responses

- **`202`** — Accepted. The response returns the append event identifier in `data.id`.
  ```json
  {
    "description": "Response body after successfully requesting a task message append.",
    "type": "object",
    "example": {
      "meta": {
        "orgId": "658d1102-8c11-4850-a809-d7a99cc1c22f"
      },
      "data": {
        "id": "123e4567-e89b-12d3-a456-426614174000"
      }
    },
    "required": [
      "meta",
      "data"
    ],
    "properties": {
      "meta": {
        "type": "object",
        "description": "Response metadata.",
        "required": [
          "orgId"
        ],
        "properties": {
          "orgId": {
            "type": "string",
            "format": "uuid",
            "description": "UUID of the organization, inferred from the authorization token.",
            "example": "658d1102-8c11-4850-a809-d7a99cc1c22f"
          }
        }
      },
      "data": {
        "type": "object",
        "description": "Response data.",
        "required": [
          "id"
        ],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "description": "Append event identifier for the message. If `aliasId` in the Append Task Message request is a valid UUID, the platform reuses it as the event identifier; otherwise a UUID is generated. Use this ID to correlate downstream webhook delivery for the appended message.",
            "example": "123e4567-e89b-12d3-a456-426614174000"
          }
        }
      }
    },
    "$$ref": "#/components/schemas/TaskMessageResponse"
  }
  ```
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`429`** — Too Many Requests
- **`500`** — Internal Server Error

---

### 4.4 Tasks Call Control: Assign Task

**Endpoint:** `POST /v1/tasks/{taskId}/assign`

Access this endpoint when users such as administrators, supervisors, or agents with an agent license need to assign tasks to themselves. Authorization requires the `cjp:user` scope. For a list of potential response messages, refer to the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user want to assign. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.5 Tasks Call Control: Consult Accept Task

**Endpoint:** `POST /v1/tasks/{taskId}/consult/accept`

Access this endpoint when the user has to accept a call to the consulting user. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.6 Tasks Call Control: Consult Conference Task

**Endpoint:** `POST /v1/tasks/{taskId}/consult/conference`

Access this endpoint when the user has to initiate a conference with the consulting user. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for a conference.",
  "properties": {
    "agentId": {
      "description": "The unique Id of the user logged in as an agent.",
      "type": "string",
      "format": "UUID",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    },
    "to": {
      "description": "The destination ID to consult, maximum length 36 characters.",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    },
    "destinationType": {
      "description": "The user can consult to another user in the team(```agent```), dial number(```dialNumber```), entry point(```entryPoint```).",
      "type": "string",
      "example": "agent"
    }
  },
  "required": [
    "to"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/ConferenceResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.7 Tasks Call Control: Consult End Task

**Endpoint:** `POST /v1/tasks/{taskId}/consult/end`

Access this endpoint when the user has to end a call with the consulting user. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for ending a consult.",
  "properties": {
    "queueId": {
      "description": "The unique ID of a particular queue, maximum length 36 characters.",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    }
  },
  "type": "object",
  "$$ref": "#/components/schemas/EndConsultRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.8 Tasks Call Control: Consult Task

**Endpoint:** `POST /v1/tasks/{taskId}/consult`

Access this endpoint when the user has to consult a call to another user. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for a consult.",
  "properties": {
    "to": {
      "description": "The destination ID to consult, maximum length 36 characters.",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    },
    "destinationType": {
      "description": "The user can consult to another user in the team(```agent```), queue(```queue```), entry point(```entryPoint```) or dial number(```dialNumber```).\n When consulting an Entry Point (EP) that is associated with multiple Directory Numbers (DNs), the consult typically goes to one of the associated DNs.",
      "type": "string",
      "example": "dialNumber"
    },
    "holdParticipants": {
      "description": "This allows the caller to specify their preference for whether the main call should be placed on hold or not during consult.",
      "type": "boolean",
      "example": true
    }
  },
  "required": [
    "to",
    "destinationType"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/ConsultResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.9 Tasks Call Control: Consult Transfer Task

**Endpoint:** `POST /v1/tasks/{taskId}/consult/transfer`

Access this endpoint when the user has to transfer a call to the consulting user. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for a consult transfer.",
  "properties": {
    "to": {
      "description": "The consulted user destination ID to transfer, maximum length 36 characters.",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    },
    "destinationType": {
      "description": "The user can transfer to another consulted user in the team(```agent```), dial number(```dialNumber```), entry point(```entryPoint```)",
      "type": "string",
      "example": "dialNumber"
    }
  },
  "required": [
    "to",
    "destinationType"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/ConsultTransferResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.10 Tasks Call Control: Create Task

**Endpoint:** `POST /v1/tasks`

This API is to create a task for work or handling assignments. Represents both inbound tasks (originating from customer-facing channels) and outbound tasks (originating from contact center to customer-facing channel). Requires 'cjp:user' scope for authorization. For a list of possible response messages, see the Call Control API Guide.

#### Request Body Schema

Request body to create a task.

```json
{
  "description": "Request body for creating a task.",
  "required": [
    "destination",
    "entryPointId",
    "mediaType"
  ],
  "type": "object",
  "properties": {
    "destination": {
      "type": "string",
      "description": "A valid customer DN, on which the response is expected, maximum length 36 characters.",
      "example": "2147751365"
    },
    "entryPointId": {
      "type": "string",
      "description": "An entryPointId for respective task. For ```CALLBACK``` and ```OUTDIAL``` this should be an outboundEP. For ```EXECUTE_FLOW``` this should be an inboundEP which is mapped to a flow that will be triggered, maximum length 36 characters.",
      "example": "510d198d-7aa7-4b75-a5ff-e61759f4f313"
    },
    "attributes": {
      "type": "object",
      "description": "This is a schema free data tuple to pass-on specific data, depending on the outboundType. Supports a maximum of 30 tuples. Each tuple can have a key up to 200 bytes (up to 200 UTF-8 characters) and a value up to 1024 bytes (up to 1024 UTF-8 characters).",
      "example": {
        "channel": "sales"
      }
    },
    "outboundType": {
      "type": "string",
      "description": "The outbound type for the task. Supported values are ```CALLBACK```, ```OUTDIAL```, and ```EXECUTE_FLOW```. Use ```OUTDIAL``` when the user is logged into the Agent Desktop and needs to make an outbound call to the customer. Use ```CALLBACK``` when the user is not logged in and needs to schedule a callback to the customer. Use ```EXECUTE_FLOW``` when the task is linked to a predefined flow triggered through an Inbound Entrypoint.",
      "example": "CALLBACK"
    },
    "mediaType": {
      "type": "string",
      "description": "The media type for the request. The ```telephony``` type is required for ```EXECUTE_FLOW``` and ```CALLBACK```. The supported value is ```telephony```.",
      "example": "telephony"
    },
    "origin": {
      "type": "string",
      "description": "The contact center number, which is an ANI Outdial number, that will be used while making a call to the customer. This field is mandatory for ```EXECUTE_FLOW``` and ```OUTDIAL``` type while it is optional for ```CALLBACK```. If not provided for ```CALLBACK``` type, default out-dial ANI configuration will be used, maximum length 36 characters. The origin value must exactly match one of the configured Outdial ANIs in the agent profile.",
      "example": "2147751364"
    },
    "callback": {
      "description": "Callback details. Required only when outboundType is set to ```CALLBACK```.",
      "type": "object",
      "required": [
        "callbackOrigin",
        "callbackType"
      ],
      "properties": {
        "callbackOrigin": {
          "type": "string",
          "description": "The source of callback request. The supported value is ```web```.",
          "example": "web"
        },
        "callbackType": {
          "type": "string",
          "description": "The type of callback. The supported value is ```immediate```.",
          "example": "immediate"
        }
      }
    },
    "customAttributes": {
      "type": "object",
      "description": "This is a schema-free data tuple to pass on specific SIP header data, Supports a maximum of 20 headers, selected alphabetically if more than 20 are present. Each header key is converted to lowercase, and hyphens are retained. The payload is restricted to 1100 bytes to comply with RFC3261 when using UDP. No header values are logged to ensure PII protection.Ex:The Caller ID Name is included as 'caller_id_name', derived from the appropriate SIP header",
      "example": {
        "x_custom_header": "val"
      }
    }
  },
  "$$ref": "#/components/schemas/CreateTaskRequest"
}
```

#### Responses

- **`201`** — The new task was successfully requested for creation
  ```json
  {
    "description": "Response body after successfully requesting a task creation.",
    "type": "object",
    "required": [
      "orgId",
      "id"
    ],
    "properties": {
      "meta": {
        "type": "object",
        "description": "Response metadata.",
        "properties": {
          "orgId": {
            "type": "string",
            "format": "uuid",
            "description": "Organization ID inferred from the authorization token.",
            "example": "658d1102-8c11-4850-a809-d7a99cc1c22f"
          }
        }
      },
      "data": {
        "type": "object",
        "description": "Response data.",
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "description": "ID of the created task. The lifecycle of the task can be tracked with this ID.",
            "example": "768d1102-8c11-4850-a809-d7a99cc1c22e"
          }
        }
      }
    },
    "$$ref": "#/components/schemas/CreateTaskResponse"
  }
  ```
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.11 Tasks Call Control: Drop Participant From Conference

**Endpoint:** `POST /v1/tasks/{taskId}/conference/participants/{participantId}/drop`

Access this endpoint when the user needs to drop a specific participant from an active conference associated with a task. This operation removes only the targeted participant while keeping the remaining parties in the conference. Requires `cjp:user` scope for  authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis)

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The taskId represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |
| `participantId` | `path` | `string` | Yes | The ID of the participant ( Agent / DN / Entry Point DN / Customer) to be dropped from the conference, maximum length 36 characters. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`429`** — Too many requests
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.12 Tasks Call Control: End Task

**Endpoint:** `POST /v1/tasks/{taskId}/end`

Access this endpoint when the user has to end either an inbound or an outbound requests. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.13 Tasks Call Control: Exit Conference Task

**Endpoint:** `POST /v1/tasks/{taskId}/conference/exit`

Access this endpoint when the user wants to exit from a conference call. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The taskId represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`402`** — Not Found
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.14 Tasks Call Control: Get Tasks

**Endpoint:** `GET /v1/tasks`

Retrieve open and closed tasks. Sorted by createdTime ascending. Uses offset-based pagination.
For this API, response compression using gzip can be enabled by including 'Accept-Encoding' header  in the request with its value as 'gzip'. 
The response will be compressed only if its size exceeds 1 MB.
If the header is not present in the request or if gzip is not listed as one of the encodings in the header's value (comma separated encodings), then API response will not be compressed and this can impact the latency as observed from clients.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `channelTypes` | `query` | `array` | No | Task channel type(s) permitted in response. Separate values with commas. Use lowercase. By default, there is no channelType filtering. |
| `from` | `query` | `integer` | Yes | Filters tasks created after the given epoch timestamp (in milliseconds). |
| `to` | `query` | `integer` | No | Filters tasks created before the given epoch timestamp (in milliseconds); queries up to the present if timestamp is not specified. |
| `pageSize` | `query` | `integer` | No | Maximum page size in the response. Maximum allowed value is 1000. Defaults to 100 items per page. |
| `orgId` | `query` | `string` | No | Organization ID to use for this operation. If unspecified, inferred from token. Token must have permission to interact with this organization. |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes.  |

#### Responses

- **`200`** — OK
  ```json
  {
    "description": "API response for a task.",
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
            "description": "Organization ID to which resources belong.",
            "example": "3dae8fdd-06e2-411a-9035-51f3719f5b65"
          }
        },
        "description": "Response metadata."
      },
      "data": {
        "type": "array",
        "description": "List of tasks retrieved according to query parameters.",
        "items": {
          "required": [
            "attributes",
            "id"
          ],
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "description": "ID of the task.",
              "example": "93912f11-6017-404b-bf14-5331890b1797"
            },
            "attributes": {
              "required": [
                "channelType",
                "createdTime",
                "lastUpdatedTime",
                "owner",
                "queue",
                "status"
              ],
              "type": "object",
              "properties": {
                "owner": {
                  "required": [
                    "id",
                    "name"
                  ],
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "ID of the agent last assigned to this task.",
                      "example": "e0c7611b-8035-443a-b7a8-dca9f8b8289b"
                    },
                    "name": {
                      "type": "string",
                      "description": "Name of the agent last assigned to this task.",
                      "example": "Joseph Lambert"
                    }
                  },
                  "description": "The owner of the task.",
                  "$$ref": "#/components/schemas/TaskOwner"
                },
                "queue": {
                  "description": "The queue where the task belongs.",
                  "required": [
                    "id",
                    "name"
                  ],
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "ID of the last queue to which the task was assigned.",
                      "example": "89cf3b93-f020-42c6-84dc-87db6a92eae7"
                    },
                    "name": {
                      "type": "string",
                      "description": "Name of the last queue to which the task was assigned.",
                      "example": "Technical Support Queue"
                    }
                  },
                  "$$ref": "#/components/schemas/TaskQueue"
                },
                "channelType": {
                  "type": "string",
                  "description": "Task channel type(s) permitted in the response. Must be lowercase. By default, there is no channel type filtering.",
                  "example": "email"
                },
                "status": {
                  "type": "string",
                  "description": "Current status of the task.",
                  "example": "created",
                  "enum": [
                    "created",
                    "queued",
                    "offered",
                    "assigned",
                    "abandoned",
                    "completed"
                  ]
                },
                "createdTime": {
                  "type": "integer",
                  "description": "Created time of the task (epoch milliseconds).",
                  "format": "int64",
                  "example": 1591702170000
                },
                "lastUpdatedTime": {
                  "type": "integer",
                  "description": "Last updated time of the task (epoch milliseconds). Updates whenever the underlying data is modified, even if the Task view of the data is the same. May also update after task \"closure\", so not suitable for finding a task's \"closed time\"",
                  "format": "int64",
                  "example": 1591712170099
                },
                "captureRequested": {
                  "type": "boolean",
                  "description": "Whether a capture has been requested for this Task. If this is true, a capture should eventually be available. False indicates no capture will be made available. If null, it is not yet known whether a capture has been requested.",
                  "example": false
                },
                "origin": {
                  "type": "string",
                  "description": "Customer's channel-specific identifier. For telephony, this is the phone number. For email and chat, this is the email address.",
                  "example": "chatuser@email.com"
                },
                "destination": {
                  "type": "string",
                  "description": "Destination the customer contacted. For telephony, this is the number the contact called. For chat, this is the URL of the page where the chat takes place. For email, it is the email address contacted.",
                  "example": "+18005555555"
                },
                "direction": {
                  "type": "string",
                  "description": "Indicates which party initiated the Task. If \"inbound\", call was initiated by customer. If \"outbound\", was initiated by system as part of campaign. If \"outdial\", was initiated by an agent.",
                  "example": "inbound"
                },
                "reasonCode": {
                  "type": "string",
                  "description": "Reason code specified by customer to indicate main aim of the task",
                  "example": "Credit"
                }
              },
              "description": "Attributes of the task.",
              "$$ref": "#/components/schemas/TaskAttributes"
            }
          },
          "description": "List of tasks retrieved according to query parameters.",
          "$$ref": "#/components/schemas/Task"
        }
      }
    },
    "$$ref": "#/components/schemas/TaskApiResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "description": "Response body for an API error.",
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "description": "An object containing details about the error.",
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "A message providing details about the error.",
            "items": {
              "description": "An error message providing details about the operation failure.",
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        }
      }
    },
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "description": "Response body for an API error.",
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "description": "An object containing details about the error.",
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "A message providing details about the error.",
            "items": {
              "description": "An error message providing details about the operation failure.",
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        }
      }
    },
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`403`** — Forbidden
- **`413`** — Content Too Large
  ```json
  {
    "description": "Response body for an API error.",
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "description": "An object containing details about the error.",
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "A message providing details about the error.",
            "items": {
              "description": "An error message providing details about the operation failure.",
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        }
      }
    },
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`422`** — Unprocessable Entity
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "description": "Response body for an API error.",
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. \n\nWhen specified in a request, it can be used for co-relating events across services",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "description": "An object containing details about the error.",
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "A message providing details about the error.",
            "items": {
              "description": "An error message providing details about the operation failure.",
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "A human readable explanation for the occurrence of an error.",
                  "example": "Incorrect Credentials."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        }
      }
    },
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`503`** — The service is currently unavailable to serve the requests

---

### 4.15 Tasks Call Control: Hold Task

**Endpoint:** `POST /v1/tasks/{taskId}/hold`

Access this endpoint when the user has to hold a call. When an user is in consulting state, the task will be put on hold. It is not applicable for chats and emails. Requires one of the following scopes 'cjp:user','cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for media resource.",
  "properties": {
    "mediaResourceId": {
      "description": "It is an identifier of a media resource, maximum length 36 characters",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    }
  },
  "required": [
    "mediaResourceId"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/MediaResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.16 Tasks Call Control: Pause Recording Task

**Endpoint:** `POST /v1/tasks/{taskId}/record/pause`

When configured by the administrator, telephony tasks are often being recorded for various reasons. When an user is handling sensitive customer information, he/she might want to pause the recording and later on resume recording. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis). Requires OAuth scope cjp:user. The authenticated user must have a UserProfile of type Agent to access this API.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.17 Tasks Call Control: Pause Task

**Endpoint:** `POST /v1/tasks/{taskId}/pause`

Access this endpoint when users such as administrators, supervisors, or agents with an agent license need to pause a task that cannot be handled immediately. This API is supported only for non-real-time digital channels, such as email, social, etc. Authorization requires the `cjp:user` scope. For a list of potential response messages, refer to the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the interaction or task that the user wants to pause. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized
- **`403`** — Forbidden Request
- **`404`** — Not Found
- **`429`** — Too many requests
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.18 Tasks Call Control: Reject Task

**Endpoint:** `POST /v1/tasks/{taskId}/reject`

Access this endpoint when the user has to reject a task. Once a task is rejected, the status of the user goes to idle from available. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for media resource.",
  "properties": {
    "mediaResourceId": {
      "description": "It is an identifier of a media resource, maximum length 36 characters",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    }
  },
  "required": [
    "mediaResourceId"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/MediaResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.19 Tasks Call Control: Remove Preview Task

**Endpoint:** `POST /v1/dialer/campaign/{campaignId}/preview-task/{taskId}/remove`

API to remove the preview campaign task offered to the agent

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |
| `campaignId` | `path` | `string` | Yes | The unique ID represents the campaign that the user is currently working on. |

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Invalid or absent authorization header
- **`403`** — Invalid OAuth 2.0 Bearer Token
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.20 Tasks Call Control: Resume Recording Task

**Endpoint:** `POST /v1/tasks/{taskId}/record/resume`

When configured by the administrator, telephony tasks are often being recorded for various reasons. When an user is handling sensitive customer information, he/she might resume the recording after the pause. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis). Requires OAuth scope cjp:user. The authenticated user must have a UserProfile of type Agent to access this API.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for resuming a recording.",
  "properties": {
    "autoResumed": {
      "description": "The setting to mention if the recording has to resume automatically.",
      "type": "boolean",
      "example": true
    }
  },
  "required": [
    "autoResumed"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/ResumeRecordingResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.21 Tasks Call Control: Resume Task

**Endpoint:** `POST /v1/tasks/{taskId}/resume`

Access this endpoint when users such as administrators, supervisors, or agents with an agent license need to resume a previously paused task. This API is supported only for non-real-time digital channels, such as email, social, etc. Authorization requires the `cjp:user` scope. For a list of potential response messages, refer to the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the interaction or task that the user wants to resume. |

#### Responses

- **`202`** — The request is accepted for processing
- **`401`** — Unauthorized
- **`403`** — Forbidden Request
- **`404`** — Not Found
- **`429`** — Too many requests
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.22 Tasks Call Control: Skip Preview Task

**Endpoint:** `POST /v1/dialer/campaign/{campaignId}/preview-task/{taskId}/skip`

API to skip the preview campaign task offered to the agent.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |
| `campaignId` | `path` | `string` | Yes | The unique ID represents the campaign that the user is currently working on. |

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Invalid or absent authorization header
- **`403`** — Invalid OAuth 2.0 Bearer Token
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.23 Tasks Call Control: Transfer Task

**Endpoint:** `POST /v1/tasks/{taskId}/transfer`

Access this endpoint when the user has to transfer a call to another user. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' scope for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for transferring a task.",
  "properties": {
    "to": {
      "description": "The user destination ID or the entry point ID to transfer, maximum length 43 characters.",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    },
    "destinationType": {
      "description": "The user can transfer to another user in the team(```agent```), queue(```queue```), dial number(```dialNumber```), entry point(```entrypointDialNumber```).",
      "type": "string",
      "example": "dialNumber"
    }
  },
  "required": [
    "to",
    "destinationType"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/TransferResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.24 Tasks Call Control: Unhold Task

**Endpoint:** `POST /v1/tasks/{taskId}/unhold`

Access this endpoint when the user has to resume a call from hold. When an user is done consulting, the previously held interaction with the customer should be resumed. It is not applicable for chats and emails. Requires one of the following scopes 'cjp:user','cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for media resource.",
  "properties": {
    "mediaResourceId": {
      "description": "It is an identifier of a media resource, maximum length 36 characters",
      "type": "string",
      "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
    }
  },
  "required": [
    "mediaResourceId"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/MediaResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.25 Tasks Call Control: Update Task

**Endpoint:** `PATCH /v1/tasks/{taskId}`

This API is to update a task. Represents both inbound tasks (originating from customer-facing channels) and outbound tasks (originating from contact center to customer-facing channel). Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization.. For a list of possible response messages, see the Call Control API Guide.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

Request body for patching a task.

```json
{
  "description": "Request body for patching a task.",
  "required": [
    "attributes"
  ],
  "type": "object",
  "properties": {
    "attributes": {
      "type": "object",
      "description": "This is a schema free data tuple to pass-on specific data, depending on the outboundType. Supports a maximum of 30 tuples. Each tuple can have a key up to 200 bytes (up to 200 UTF-8 characters) and a value up to 1024 bytes (up to 1024 UTF-8 characters).",
      "example": {
        "channel": "sales"
      }
    }
  },
  "$$ref": "#/components/schemas/PatchTaskRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

### 4.26 Tasks Call Control: Wrap Up Task

**Endpoint:** `POST /v1/tasks/{taskId}/wrapup`

Access this endpoint when the user has to wrap up a call. Requires one of the following scopes 'cjp:user' or 'cloud-contact-center:pod_conv' for authorization. For a list of possible response messages, see the [Call Control API Guide](/docs/contact-control-apis).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `taskId` | `path` | `string` | Yes | The unique ID represents the task that the user is currently working on. It will be generated automatically during the creation of a new task. |

#### Request Body Schema

```json
{
  "description": "Request body for wrapping up a task.",
  "properties": {
    "auxCodeId": {
      "description": "Auxiliary codes are status codes which an agent can select in Webex Contact Center Agent Desktop. They are of two types: ```Idle``` and ```Wrap-Up``` codes, and every agent profile must have one of each for the agent to use. Idle codes are used to explain an agent's unavailability to take customer contacts, such as during a lunch break or a meeting. Wrap-up codes indicate the result of customer contacts, such as successful resolution or escalation of the contact. Creating and managing auxiliary codes requires an administrator role and the appropriate cjp:config_write or cjp:config_read scopes, maximum length 36 characters.",
      "type": "string",
      "example": "AXUH3oN12eV-WekpnDpl"
    },
    "wrapUpReason": {
      "description": "Every wrap up reason will have an unique auxillary code. Use this field to specify the reason for wrapping up the call, maximum length 128 characters.",
      "type": "string",
      "example": "Sales"
    }
  },
  "required": [
    "wrapUpReason",
    "auxCodeId"
  ],
  "type": "object",
  "$$ref": "#/components/schemas/WrapUpResourceRequest"
}
```

#### Responses

- **`202`** — The request is accepted for processing
- **`400`** — Bad Request
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---
