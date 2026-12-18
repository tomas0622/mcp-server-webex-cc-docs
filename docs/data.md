# Webex Contact Center: Data Documentation & Schema Reference

This document is an automated structured reference of all API endpoints under **Webex Contact Center: Data**, including OpenAPI specifications, HTTP methods, paths, parameters, request body schemas, and response schemas.

## Table of Contents

- [1. Data: Data Sources](#1-data--data-sources)
- [2. Data: Estimated Wait Time](#2-data--estimated-wait-time)
- [3. Data: External Data Updates](#3-data--external-data-updates)
- [4. Data: Notification](#4-data--notification)
- [5. Data: Queue Statistics](#5-data--queue-statistics)
- [6. Data: Realtime](#6-data--realtime)
- [7. Data: Search](#7-data--search)
- [8. Data: Search Metadata](#8-data--search-metadata)
- [9. Data: Subscriptions](#9-data--subscriptions)
- [10. Data: Usage Reports](#10-data--usage-reports)

---

## 1. Data: Data Sources

### 1.1 Data Sources: Delete a Data Source

**Endpoint:** `DELETE /dataSources/{dataSourceId}`

Deletes a data source by ID.

Specify the data source ID in the `dataSourceId` URI parameter.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `dataSourceId` | `path` | `string` | Yes | The unique identifier for the data source. |

#### Responses

- **`204`** — No Content
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`404`** — Not Found: The URI requested is invalid or the resource requested, such as a user, does not exist. Also returned when the requested format is not supported by the requested method.
- **`405`** — Method Not Allowed: The request was made to a resource using an HTTP request method that is not supported.
- **`409`** — Conflict: The request could not be processed because it conflicts with some established rule of the system. For example, a person may not be added to a room more than once.
- **`410`** — Gone: The requested resource is no longer available.
- **`415`** — Unsupported Media Type: The request was made to a resource without specifying a media type or used a media type that is not supported.
- **`423`** — Locked: The requested resource is temporarily unavailable. A Retry-After header may be present that specifies how many seconds you need to wait before attempting the request again.
- **`428`** — Precondition Required: File(s) cannot be scanned for malware and need to be force downloaded.
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 1.2 Data Sources: Register a Data Source

**Endpoint:** `POST /dataSources`

Register a data source with the Webex BYODS system. Authenticate using a Service App with the `spark-admin:datasource_write` scope.
Schema IDs determine the types of data Webex sends to the DAP and the expected responses. Use the Data Source Schemas endpoints to inspect the available schemas.

#### Request Body Schema

```json
{
  "example": {
    "audience": "MedDocVirtualAgent",
    "nonce": "jeieu38udue83u398",
    "schemaId": "78efc775-dccb-45ca-9acf-989a4a59f788",
    "subject": "callAudioData",
    "tokenLifetimeMinutes": 60,
    "url": "https://www.byods.com/service1"
  },
  "properties": {
    "audience": {
      "description": "The JWT `aud` (audience) claim. This is usually the DAP application's name.",
      "type": "string"
    },
    "nonce": {
      "description": "A unique nonce used when encrypting the JWT.",
      "type": "string"
    },
    "schemaId": {
      "description": "The schema ID used for the data exchange.",
      "type": "string"
    },
    "subject": {
      "description": "The JWT `sub` (subject) claim. This usually describes the application's function.",
      "type": "string"
    },
    "tokenLifetimeMinutes": {
      "description": "The JWT lifetime, in minutes. Before the token expires, provide a new token or Webex will stop delivering data. Must be 1440 or less.",
      "type": "number"
    },
    "url": {
      "description": "The URL of the endpoint where Webex will send the data.",
      "type": "string"
    }
  },
  "type": "object"
}
```

#### Responses

- **`200`** — OK
  ```json
  {
    "properties": {
      "audience": {
        "description": "The JWT `aud` (audience) claim. This is usually the DAP application's name.",
        "type": "string"
      },
      "errorMessage": {
        "description": "The error message shown in Control Hub when `status` is set to `disabled`.",
        "type": "string"
      },
      "id": {
        "description": "The data source ID.",
        "type": "string"
      },
      "nonce": {
        "description": "A unique nonce used when encrypting the JWT.",
        "type": "string"
      },
      "schemaId": {
        "description": "The schema ID used for the data exchange.",
        "type": "string"
      },
      "status": {
        "description": "The data source status: `active` or `disabled`.",
        "type": "string"
      },
      "subject": {
        "description": "The JWT `sub` (subject) claim. This usually describes the application's function.",
        "type": "string"
      },
      "tokenLifetimeMinutes": {
        "description": "The JWT lifetime, in minutes. Before the token expires, provide a new token or Webex will stop delivering data.",
        "type": "number"
      },
      "url": {
        "description": "The URL of the endpoint where Webex will send the data.",
        "type": "string"
      }
    },
    "type": "object"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`404`** — Not Found: The URI requested is invalid or the resource requested, such as a user, does not exist. Also returned when the requested format is not supported by the requested method.
- **`405`** — Method Not Allowed: The request was made to a resource using an HTTP request method that is not supported.
- **`409`** — Conflict: The request could not be processed because it conflicts with some established rule of the system. For example, a person may not be added to a room more than once.
- **`410`** — Gone: The requested resource is no longer available.
- **`415`** — Unsupported Media Type: The request was made to a resource without specifying a media type or used a media type that is not supported.
- **`423`** — Locked: The requested resource is temporarily unavailable. A Retry-After header may be present that specifies how many seconds you need to wait before attempting the request again.
- **`428`** — Precondition Required: File(s) cannot be scanned for malware and need to be force downloaded.
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 1.3 Data Sources: Retrieve All Data Sources

**Endpoint:** `GET /dataSources/`

Lists all data sources registered by the Service App. Requires the `spark-admin:datasource_read` scope.

#### Responses

- **`200`** — OK
  ```json
  {
    "properties": {
      "items": {
        "items": {},
        "type": "array"
      }
    },
    "type": "object"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`404`** — Not Found: The URI requested is invalid or the resource requested, such as a user, does not exist. Also returned when the requested format is not supported by the requested method.
- **`405`** — Method Not Allowed: The request was made to a resource using an HTTP request method that is not supported.
- **`409`** — Conflict: The request could not be processed because it conflicts with some established rule of the system. For example, a person may not be added to a room more than once.
- **`410`** — Gone: The requested resource is no longer available.
- **`415`** — Unsupported Media Type: The request was made to a resource without specifying a media type or used a media type that is not supported.
- **`423`** — Locked: The requested resource is temporarily unavailable. A Retry-After header may be present that specifies how many seconds you need to wait before attempting the request again.
- **`428`** — Precondition Required: File(s) cannot be scanned for malware and need to be force downloaded.
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 1.4 Data Sources: Retrieve Data Source Details

**Endpoint:** `GET /dataSources/{dataSourceId}`

Retrieves details for a data source by ID. Use a Service App token with the `spark-admin:datasource_read` scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `dataSourceId` | `path` | `string` | Yes | The unique identifier for the data source. |

#### Responses

- **`200`** — OK
  ```json
  {
    "properties": {
      "audience": {
        "description": "The JWT `aud` (audience) claim. This is usually the DAP application's name.",
        "type": "string"
      },
      "errorMessage": {
        "description": "The error message shown in Control Hub when `status` is set to `disabled`.",
        "type": "string"
      },
      "id": {
        "description": "The data source ID.",
        "type": "string"
      },
      "nonce": {
        "description": "A unique nonce used when encrypting the JWT.",
        "type": "string"
      },
      "schemaId": {
        "description": "The schema ID used for the data exchange.",
        "type": "string"
      },
      "status": {
        "description": "The data source status: `active` or `disabled`.",
        "type": "string"
      },
      "subject": {
        "description": "The JWT `sub` (subject) claim. This usually describes the application's function.",
        "type": "string"
      },
      "tokenLifetimeMinutes": {
        "description": "The JWT lifetime, in minutes. Before the token expires, provide a new token or Webex will stop delivering data.",
        "type": "number"
      },
      "url": {
        "description": "The URL of the endpoint where Webex will send the data.",
        "type": "string"
      }
    },
    "type": "object"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`404`** — Not Found: The URI requested is invalid or the resource requested, such as a user, does not exist. Also returned when the requested format is not supported by the requested method.
- **`405`** — Method Not Allowed: The request was made to a resource using an HTTP request method that is not supported.
- **`409`** — Conflict: The request could not be processed because it conflicts with some established rule of the system. For example, a person may not be added to a room more than once.
- **`410`** — Gone: The requested resource is no longer available.
- **`415`** — Unsupported Media Type: The request was made to a resource without specifying a media type or used a media type that is not supported.
- **`423`** — Locked: The requested resource is temporarily unavailable. A Retry-After header may be present that specifies how many seconds you need to wait before attempting the request again.
- **`428`** — Precondition Required: File(s) cannot be scanned for malware and need to be force downloaded.
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 1.5 Data Sources: Retrieve Data Source Schemas

**Endpoint:** `GET /dataSources/schemas`

Lists the available data source schemas. A valid API access token is required, but no specific scope is needed.

#### Responses

- **`200`** — OK
  ```json
  {
    "properties": {
      "items": {
        "items": {},
        "type": "array"
      }
    },
    "type": "object"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`404`** — Not Found: The URI requested is invalid or the resource requested, such as a user, does not exist. Also returned when the requested format is not supported by the requested method.
- **`405`** — Method Not Allowed: The request was made to a resource using an HTTP request method that is not supported.
- **`409`** — Conflict: The request could not be processed because it conflicts with some established rule of the system. For example, a person may not be added to a room more than once.
- **`410`** — Gone: The requested resource is no longer available.
- **`415`** — Unsupported Media Type: The request was made to a resource without specifying a media type or used a media type that is not supported.
- **`423`** — Locked: The requested resource is temporarily unavailable. A Retry-After header may be present that specifies how many seconds you need to wait before attempting the request again.
- **`428`** — Precondition Required: File(s) cannot be scanned for malware and need to be force downloaded.
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 1.6 Data Sources: Retrieve Details of a Specific Data Source Schema

**Endpoint:** `GET /dataSources/schemas/{schemaId}`

Retrieves details for a specific data source schema by schema ID. A valid API access token is required, but no specific scope is needed.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `schemaId` | `path` | `string` | Yes | The unique identifier for the schema. |

#### Responses

- **`200`** — OK
  ```json
  {
    "properties": {
      "appType": {
        "description": "The application type used for the schema.",
        "type": "string"
      },
      "createdAt": {
        "description": "The date and time when the schema was created.",
        "type": "string"
      },
      "id": {
        "description": "The schema ID.",
        "type": "string"
      },
      "protocol": {
        "description": "The connection protocol used by the schema.",
        "type": "string"
      },
      "serviceType": {
        "description": "The service type, such as web or contact center.",
        "type": "string"
      },
      "url": {
        "description": "The URL where the schema can be inspected.",
        "type": "string"
      }
    },
    "type": "object"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`404`** — Not Found: The URI requested is invalid or the resource requested, such as a user, does not exist. Also returned when the requested format is not supported by the requested method.
- **`405`** — Method Not Allowed: The request was made to a resource using an HTTP request method that is not supported.
- **`409`** — Conflict: The request could not be processed because it conflicts with some established rule of the system. For example, a person may not be added to a room more than once.
- **`410`** — Gone: The requested resource is no longer available.
- **`415`** — Unsupported Media Type: The request was made to a resource without specifying a media type or used a media type that is not supported.
- **`423`** — Locked: The requested resource is temporarily unavailable. A Retry-After header may be present that specifies how many seconds you need to wait before attempting the request again.
- **`428`** — Precondition Required: File(s) cannot be scanned for malware and need to be force downloaded.
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 1.7 Data Sources: Update a Data Source

**Endpoint:** `PUT /dataSources/{dataSourceId}`

Updates a data source. The fields you can update are `audience`, `subject`, `nonce`, `url`, and `tokenLifetimeMinutes`.
You can set `status` from `active` to `disabled` only if you provide an `errorMessage`, which may be shown to the customer administrator in Control Hub.
Update tokens before they expire to prevent service interruption.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `dataSourceId` | `path` | `string` | Yes | The unique identifier for the data source. |

#### Request Body Schema

```json
{
  "properties": {
    "audience": {
      "description": "The JWT `aud` (audience) claim. This is usually the DAP application's name.",
      "example": "MedDocVirtualAgent",
      "type": "string"
    },
    "errorMessage": {
      "description": "The error message shown in Control Hub when `status` is set to `disabled`.",
      "example": "down for maintenance",
      "type": "string"
    },
    "nonce": {
      "description": "A unique nonce used when encrypting the JWT.",
      "example": "jeieu38udue83u398",
      "type": "string"
    },
    "schemaId": {
      "description": "The schema ID used for the data exchange.",
      "example": "78efc775-dccb-45ca-9acf-989a4a59f788",
      "type": "string"
    },
    "status": {
      "description": "The data source status: `active` or `disabled`.",
      "example": "active",
      "type": "string"
    },
    "subject": {
      "description": "The JWT `sub` (subject) claim. This usually describes the application's function.",
      "example": "callAudioData",
      "type": "string"
    },
    "tokenLifetimeMinutes": {
      "description": "The JWT lifetime, in minutes. Before the token expires, provide a new token or Webex will stop delivering data. Must be 1440 or less.",
      "example": 60,
      "type": "number"
    },
    "url": {
      "description": "The URL of the endpoint where Webex will send the data.",
      "example": "https://www.byods.com/service1",
      "type": "string"
    }
  },
  "type": "object"
}
```

#### Responses

- **`200`** — OK
  ```json
  {
    "properties": {
      "audience": {
        "description": "The JWT `aud` (audience) claim. This is usually the DAP application's name.",
        "type": "string"
      },
      "errorMessage": {
        "description": "The error message shown in Control Hub when `status` is set to `disabled`.",
        "type": "string"
      },
      "id": {
        "description": "The data source ID.",
        "type": "string"
      },
      "nonce": {
        "description": "A unique nonce used when encrypting the JWT.",
        "type": "string"
      },
      "schemaId": {
        "description": "The schema ID used for the data exchange.",
        "type": "string"
      },
      "status": {
        "description": "The data source status: `active` or `disabled`.",
        "type": "string"
      },
      "subject": {
        "description": "The JWT `sub` (subject) claim. This usually describes the application's function.",
        "type": "string"
      },
      "tokenLifetimeMinutes": {
        "description": "The JWT lifetime, in minutes. Before the token expires, provide a new token or Webex will stop delivering data.",
        "type": "number"
      },
      "url": {
        "description": "The URL of the endpoint where Webex will send the data.",
        "type": "string"
      }
    },
    "type": "object"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further.
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`404`** — Not Found: The URI requested is invalid or the resource requested, such as a user, does not exist. Also returned when the requested format is not supported by the requested method.
- **`405`** — Method Not Allowed: The request was made to a resource using an HTTP request method that is not supported.
- **`409`** — Conflict: The request could not be processed because it conflicts with some established rule of the system. For example, a person may not be added to a room more than once.
- **`410`** — Gone: The requested resource is no longer available.
- **`415`** — Unsupported Media Type: The request was made to a resource without specifying a media type or used a media type that is not supported.
- **`423`** — Locked: The requested resource is temporarily unavailable. A Retry-After header may be present that specifies how many seconds you need to wait before attempting the request again.
- **`428`** — Precondition Required: File(s) cannot be scanned for malware and need to be force downloaded.
- **`429`** — Too Many Requests: Too many requests have been sent in a given amount of time and the request has been rate limited. A Retry-After header should be present that specifies how many seconds you need to wait before a successful request can be made.
- **`500`** — Internal Server Error: Something went wrong on the server. If the issue persists, feel free to contact the [Webex Developer Support team](/explore/support).
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

## 2. Data: Estimated Wait Time

### 2.1 Estimated Wait Time: Get Estimated Wait Time

**Endpoint:** `GET /v1/ewt`

Retrieve Estimated Wait Time information for a specified look back interval for a specific orgId and queueId combination, with ability to customomize maxCV and minValidSamples (See description above).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `queueId` | `query` | `string` | Yes | Id of the queue for which the EWT is to be returned |
| `lookbackMinutes` | `query` | `integer` | Yes | Integer between 5 and 240 (4 hours) signifying how long back to look at the data points to determine EWT for this queue |
| `maxCV` | `query` | `integer` | No | This an optional parameter. Maximum value of Coefficient of Variance in a subset of samples (wait times for tasks that got connected to agent in one minute interval) to determine whether the average of such values should be treated as a valid sample for EWT computation. If its not passed it takes the default value of 40 % |
| `minValidSamples` | `query` | `integer` | No | This an optional parameter. Minimum value of percentage of valid samples (with respect to total number of samples) in the specified lookbackMinutes minutes. If its not passed it takes the default value of 40 % |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes.  |
| `orgId` | `query` | `string` | No | Organization ID to use for this operation. If unspecified, inferred from token. Token must have permission to interact with this organization. |

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "object",
    "properties": {
      "estimatedWaitTime": {
        "type": "number",
        "description": "The estimated wait time in milli seconds.",
        "format": "double",
        "example": 20349.12
      }
    },
    "$$ref": "#/components/schemas/EWTApiResponse"
  }
  ```
- **`204`** — Not enough valid samples were found to compute the estimate wait time. Refer the parameters, lookbackMinutes, maxCV and minValidSamples to tune the API behavior 
 Note : For an Invalid queue value we return a 204
- **`400`** — Validation Error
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
            "items": {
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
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
            "items": {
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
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
            "items": {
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`503`** — The service is currently unavailable to serve the requests

---

## 3. Data: External Data Updates

### 3.1 External Data Updates: Update Task Global Variables

**Endpoint:** `PUT /v1/data/updateExternal`

Updates numeric global variable values associated with a completed Webex Contact Center task. The request must identify the organization and task along with its start and end timestamps. The task should have ended within two days prior to the time of making the request.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `X-ORGANIZATION-ID` | `header` | `string` | No | Organization identifier used for partner or delegated access. |
| `TrackingId` | `header` | `string` | No | Optional identifier used for request traceability, debugging, and error reporting. |

#### Request Body Schema

When using Try It, replace the example timestamps with values from a task that ended within the preceding two days.

```json
{
  "type": "object",
  "description": "Request payload for updating task global variables.",
  "required": [
    "orgId",
    "updateType",
    "data"
  ],
  "properties": {
    "orgId": {
      "type": "string",
      "description": "Organization identifier. It must correspond to the organization associated with the bearer token or the `X-ORGANIZATION-ID` header.",
      "format": "uuid",
      "minLength": 36,
      "maxLength": 36,
      "pattern": "^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$",
      "example": "3dae8fdd-06e2-411a-9035-51f3719f5b65"
    },
    "updateType": {
      "type": "string",
      "description": "Specifies the update type. This value must be `contact` for the global variables update.",
      "enum": [
        "contact"
      ],
      "example": "contact"
    },
    "data": {
      "type": "array",
      "description": "Array containing the task data to update. Each request may contain only one task.",
      "minItems": 1,
      "maxItems": 1,
      "example": [
        {
          "id": "315fbb91-2288-427c-9588-ec764cd46ea4",
          "startTimestamp": "2026-09-22T10:00:00.000Z",
          "endTimestamp": "2026-09-22T10:30:00.000Z",
          "globalVariables": [
            {
              "name": "UpSell",
              "value": 12
            },
            {
              "name": "CustomerHappiness",
              "value": 7.5
            }
          ]
        }
      ],
      "items": {
        "type": "object",
        "description": "Data to update for the specified task.",
        "required": [
          "id",
          "startTimestamp",
          "endTimestamp",
          "globalVariables"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "Unique identifier of the task to update (`taskId`).",
            "format": "uuid",
            "minLength": 36,
            "maxLength": 36,
            "pattern": "^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$",
            "example": "315fbb91-2288-427c-9588-ec764cd46ea4"
          },
          "startTimestamp": {
            "type": "string",
            "format": "date-time",
            "pattern": "^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}\\.\\d{3}Z$",
            "description": "Task start timestamp in UTC using `yyyy-MM-dd'T'HH:mm:ss.SSS'Z'` format.",
            "example": "2026-09-22T10:00:00.000Z"
          },
          "endTimestamp": {
            "type": "string",
            "format": "date-time",
            "pattern": "^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}\\.\\d{3}Z$",
            "description": "Task end timestamp in UTC using `yyyy-MM-dd'T'HH:mm:ss.SSS'Z'` format. The task must have ended within the preceding two days.",
            "example": "2026-09-22T10:30:00.000Z"
          },
          "globalVariables": {
            "type": "array",
            "description": "Global variables to be updated. This array must contain a maximum of 30 entries.",
            "minItems": 1,
            "maxItems": 30,
            "example": [
              {
                "name": "UpSell",
                "value": 12
              }
            ],
            "items": {
              "type": "object",
              "description": "Represents a numeric global variable as configured for the organization in Control Hub.",
              "required": [
                "name",
                "value"
              ],
              "properties": {
                "name": {
                  "type": "string",
                  "description": "Name of the global variable.",
                  "example": "UpSell"
                },
                "value": {
                  "type": "number",
                  "description": "Numeric value of the global variable. Integer, long, and double values are supported.",
                  "example": 12
                }
              },
              "$$ref": "#/components/schemas/GlobalVariable"
            }
          }
        },
        "$$ref": "#/components/schemas/DataToBeUpdated"
      }
    }
  },
  "example": {
    "orgId": "3dae8fdd-06e2-411a-9035-51f3719f5b65",
    "updateType": "contact",
    "data": [
      {
        "id": "315fbb91-2288-427c-9588-ec764cd46ea4",
        "startTimestamp": "2026-09-22T10:00:00.000Z",
        "endTimestamp": "2026-09-22T10:30:00.000Z",
        "globalVariables": [
          {
            "name": "UpSell",
            "value": 12
          },
          {
            "name": "CustomerHappiness",
            "value": 7.5
          }
        ]
      }
    ]
  },
  "$$ref": "#/components/schemas/UpdateRequest"
}
```

#### Responses

- **`202`** — Accepted. The request passed configuration-level validation and was accepted for processing. Additional interaction-level validation may occur after acceptance.
  ```json
  {
    "type": "object",
    "required": [
      "trackingId",
      "response"
    ],
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "Identifier used to trace the request within the application logs.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "response": {
        "type": "object",
        "required": [
          "key",
          "message"
        ],
        "properties": {
          "key": {
            "type": "string",
            "description": "HTTP status code confirming request acceptance.",
            "enum": [
              "202"
            ],
            "example": "202"
          },
          "message": {
            "type": "array",
            "description": "One or more messages describing the result.",
            "minItems": 1,
            "example": [
              {
                "description": "Request has been accepted."
              }
            ],
            "items": {
              "type": "object",
              "required": [
                "description"
              ],
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Human-readable description of the result.",
                  "example": "Request has been accepted."
                }
              },
              "$$ref": "#/components/schemas/OperationMessage"
            }
          }
        },
        "description": "Details confirming that the request was accepted.",
        "example": {
          "key": "202",
          "message": [
            {
              "description": "Request has been accepted."
            }
          ]
        }
      }
    },
    "example": {
      "trackingId": "c1a4fcef-aee2-4dea-8977-29f594760552",
      "response": {
        "key": "202",
        "message": [
          {
            "description": "Request has been accepted."
          }
        ]
      }
    }
  }
  ```
- **`400`** — Bad Request. The request is missing required data or contains invalid organization, task, timestamp, update type, or global-variable information.
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "Identifier used to trace the request within the application logs.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "Application-defined error code.",
            "example": "400"
          },
          "message": {
            "type": "array",
            "description": "One or more human-readable error messages.",
            "example": [
              {
                "description": "The request is invalid."
              }
            ],
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Human-readable explanation of the error.",
                  "example": "The request contains an invalid updateType."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "Details describing the request failure.",
        "example": {
          "key": "400",
          "message": [
            {
              "description": "The request is invalid."
            }
          ]
        }
      }
    },
    "example": {
      "trackingId": "c1a4fcef-aee2-4dea-8977-29f594760552",
      "error": {
        "key": "400",
        "message": [
          {
            "description": "The request contains an invalid updateType."
          }
        ]
      }
    }
  }
  ```
- **`401`** — Unauthorized. Authentication credentials are missing or invalid.
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "Identifier used to trace the request within the application logs.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "Application-defined error code.",
            "example": "400"
          },
          "message": {
            "type": "array",
            "description": "One or more human-readable error messages.",
            "example": [
              {
                "description": "The request is invalid."
              }
            ],
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Human-readable explanation of the error.",
                  "example": "The request contains an invalid updateType."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "Details describing the request failure.",
        "example": {
          "key": "400",
          "message": [
            {
              "description": "The request is invalid."
            }
          ]
        }
      }
    },
    "example": {
      "trackingId": "c1a4fcef-aee2-4dea-8977-29f594760552",
      "error": {
        "key": "401",
        "message": [
          {
            "description": "Authentication credentials are missing or invalid."
          }
        ]
      }
    }
  }
  ```
- **`403`** — Forbidden. The caller does not have the required scopes or roles.
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "Identifier used to trace the request within the application logs.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "Application-defined error code.",
            "example": "400"
          },
          "message": {
            "type": "array",
            "description": "One or more human-readable error messages.",
            "example": [
              {
                "description": "The request is invalid."
              }
            ],
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Human-readable explanation of the error.",
                  "example": "The request contains an invalid updateType."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "Details describing the request failure.",
        "example": {
          "key": "400",
          "message": [
            {
              "description": "The request is invalid."
            }
          ]
        }
      }
    },
    "example": {
      "trackingId": "c1a4fcef-aee2-4dea-8977-29f594760552",
      "error": {
        "key": "403",
        "message": [
          {
            "description": "The caller does not have the required permissions."
          }
        ]
      }
    }
  }
  ```
- **`423`** — Locked. The API is disabled by a feature flag or service kill switch.
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "Identifier used to trace the request within the application logs.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "Application-defined error code.",
            "example": "400"
          },
          "message": {
            "type": "array",
            "description": "One or more human-readable error messages.",
            "example": [
              {
                "description": "The request is invalid."
              }
            ],
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Human-readable explanation of the error.",
                  "example": "The request contains an invalid updateType."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "Details describing the request failure.",
        "example": {
          "key": "400",
          "message": [
            {
              "description": "The request is invalid."
            }
          ]
        }
      }
    },
    "example": {
      "trackingId": "c1a4fcef-aee2-4dea-8977-29f594760552",
      "error": {
        "key": "423",
        "message": [
          {
            "description": "The API is currently locked."
          }
        ]
      }
    }
  }
  ```
- **`429`** — Too Many Requests. The organization has exceeded the rate limit of five requests per second.
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "Identifier used to trace the request within the application logs.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "Application-defined error code.",
            "example": "400"
          },
          "message": {
            "type": "array",
            "description": "One or more human-readable error messages.",
            "example": [
              {
                "description": "The request is invalid."
              }
            ],
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Human-readable explanation of the error.",
                  "example": "The request contains an invalid updateType."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "Details describing the request failure.",
        "example": {
          "key": "400",
          "message": [
            {
              "description": "The request is invalid."
            }
          ]
        }
      }
    },
    "example": {
      "trackingId": "c1a4fcef-aee2-4dea-8977-29f594760552",
      "error": {
        "key": "429",
        "message": [
          {
            "description": "The rate limit was exceeded."
          }
        ]
      }
    }
  }
  ```
- **`500`** — Internal Server Error.
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "Identifier used to trace the request within the application logs.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "properties": {
          "key": {
            "type": "string",
            "description": "Application-defined error code.",
            "example": "400"
          },
          "message": {
            "type": "array",
            "description": "One or more human-readable error messages.",
            "example": [
              {
                "description": "The request is invalid."
              }
            ],
            "items": {
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Human-readable explanation of the error.",
                  "example": "The request contains an invalid updateType."
                }
              },
              "$$ref": "#/components/schemas/OperationError"
            }
          }
        },
        "description": "Details describing the request failure.",
        "example": {
          "key": "400",
          "message": [
            {
              "description": "The request is invalid."
            }
          ]
        }
      }
    },
    "example": {
      "trackingId": "c1a4fcef-aee2-4dea-8977-29f594760552",
      "error": {
        "key": "500",
        "message": [
          {
            "description": "The service was unable to process the request."
          }
        ]
      }
    }
  }
  ```

---

## 4. Data: Notification

### 4.1 Notification: Subscribe Notification

**Endpoint:** `POST /v1/notification/subscribe`

Access this endpoint when the user has to register for a WebSocket Session. Requires one of the following accepted registration scopes: `cjp:user` or `cloud-contact-center:pod_conv`. The `cjp-hybrid-conn:read` scope is also accepted when CCE authentication is enabled. Tokens with only admin or partner roles and no accepted registration scope are rejected.

#### Request Body Schema

```json
{
  "properties": {
    "isKeepAliveEnabled": {
      "description": "This represents that a json message {\\\"keepalive\\\":\\\"true\\\"} is expected over the websocket connection from Client. This should be sent periodically (usually 4s). If there are no keep-alive messages from the client for a period of 16 seconds, the server will drop the websocket.",
      "example": true,
      "default": false,
      "type": "boolean"
    },
    "clientType": {
      "description": "ClientType is used to identify a web application differently from other web applications. It is used to group connections together for a specific user coming from that specific web application, maximum length 20 characters.",
      "example": "AgentDesktop",
      "type": "string",
      "default": "DefaultClient",
      "maxLength": 20
    },
    "allowMultiLogin": {
      "description": "This cannot be used without providing \\\"clientType\\\". When set to true, it informs the server to allow multiple logins for this user coming from the same clientType. Upto 10 multiple logins will be allowed.",
      "example": false,
      "default": false,
      "type": "boolean"
    },
    "force": {
      "description": "When true, will drop a random connection and then subscribes if connections for a user exceed maximum limit. When allowMultiLogin is false and a multi-login is attempted, if set to true will drop all connections for that user of that clientType & then subscribes.",
      "example": false,
      "default": false,
      "type": "boolean"
    }
  },
  "type": "object",
  "$$ref": "#/components/schemas/NotificationRequest"
}
```

#### Responses

- **`200`** — OK
  ```json
  {
    "properties": {
      "webSocketUrl": {
        "description": "Url used by the client to setup websocket.",
        "example": "wss://api.wxcc-us1.cisco.com/v1/notification/subscription/AgentDesktop-ffffffac0f-39fa-4122-80d8-f2c2266e6391",
        "type": "string"
      },
      "subscriptionId": {
        "description": "Id used by client to subscribe to interested events.",
        "example": "AgentDesktop-ffffffac0f-39fa-4122-80d8-f2c2266e6391",
        "type": "string"
      }
    },
    "required": [
      "webSocketUrl",
      "subscriptionId"
    ],
    "type": "object",
    "example": {
      "webSocketUrl": "wss://api.wxcc-us1.cisco.com/v1/notification/subscription/AgentDesktop-ffffffac0f-39fa-4122-80d8-f2c2266e6391",
      "subscriptionId": "AgentDesktop-ffffffac0f-39fa-4122-80d8-f2c2266e6391"
    },
    "$$ref": "#/components/schemas/NotificationResponse"
  }
  ```
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

## 5. Data: Queue Statistics

### 5.1 Queue Statistics: Get Queue Statistics

**Endpoint:** `GET /v1/queues/statistics`

Retrieve Queue statistics for a given interval of time. 
An important thing to note is that each stat produced is for a specified time window (last 15, 30, or 60 minutes etc) and is not cumulative. 
Contacts that span across intervals will also have stats broken down across intervals. For example: A contact that starts at 12:05 and ends at 12:25 will have stats for Interval A (12:00-12:15) and Interval B (12:15-12:30) assuming the interval window is for 15 minutes. 
Stats that only require the start time of the contact like 'totalOfferedTasks' and 'totalAcceptedTasks' will be counted only once and it will be present in the interval where the contact started i.e. Interval A. 
Whereas, stats that require the end time as well for calculations like 'averageHandledTime', will be present in the interval where the contact ended i.e. interval B. 

For this API, response compression using gzip can be enabled by including 'Accept-Encoding' header  in the request with its value as 'gzip'. 
The response will be compressed only if its size exceeds 1 MB.
If the header is not present in the request or if gzip is not listed as one of the encodings in the header's value (comma separated encodings), then API response will not be compressed and this can impact the latency as observed from clients.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `from` | `query` | `integer` | Yes | Start time for the query (in epoch milliseconds). Any epoch time can be passed in the input, from date will be rounded down to nearest 15 minute window. For example, epoch time of 12:05 will be rounded down to 12:00. |
| `to` | `query` | `integer` | Yes | End time for the query (in epoch milliseconds). Any epoch time can be passed in the input, from date will be rounded down to nearest 15 minute window. For example, epoch time of 12:55 will be rounded down to 12:45.  The difference between to and from time must be less than 24 hours (86400000 milliseconds). |
| `interval` | `query` | `integer` | No | Time interval (in minutes) to chunk statistics by i.e. break up the entire from-to timeframe by this interval amount so that statistics can be viewed incrementally. Supported values are 15, 30, or 60. |
| `queueIds` | `query` | `array` | No | Comma-separated list of queue IDs. A maximum of 100 values is permitted. If values are not provided, all queues for an organization are returned. |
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
        "description": "Response metadata.",
        "$$ref": "#/components/schemas/Meta"
      },
      "data": {
        "type": "array",
        "description": "List of Queue statistics records retrieved according to query parameters.",
        "items": {
          "type": "object",
          "properties": {
            "intervalStartTime": {
              "type": "integer",
              "description": "Time in GMT (milliseconds)",
              "format": "int64",
              "example": 1591702200000
            },
            "queueId": {
              "type": "string",
              "description": "The ID of the Queue.",
              "example": "06ce7234-dd3e-49e2-8763-d93766739d"
            },
            "queueName": {
              "type": "string",
              "description": "Name of the queue.",
              "example": "main-queue"
            },
            "channelType": {
              "type": "string",
              "description": "The type of channel associated with this operation.",
              "example": "telephony"
            },
            "totalOfferedTasks": {
              "type": "integer",
              "description": "Number of times tasks were offered to the agents in the queue during the interval. This count includes the ones that are accepted or rejected by the agent.",
              "format": "int32",
              "example": 7
            },
            "totalEnqueuedTasks": {
              "type": "integer",
              "description": "Number of times tasks were parked in the queue during the interval. Tasks are not parked in queue if they are offered to an agent immediately since one is available.",
              "format": "int32",
              "example": 7
            },
            "totalAssignedTasks": {
              "type": "integer",
              "description": "DEPRECATED FIELD, This field always returns 0",
              "format": "int32",
              "example": 1,
              "deprecated": true
            },
            "totalAcceptedTasks": {
              "type": "integer",
              "description": "Number of assigned tasks that were accepted in the queue.",
              "format": "int32",
              "example": 7
            },
            "totalRejectedTasks": {
              "type": "integer",
              "description": "Number of times tasks were rejected by the agents when they were offered during the interval.",
              "format": "int32",
              "example": 2
            },
            "totalAbandonedTasks": {
              "type": "integer",
              "description": "Number of assigned tasks that were abandoned in the queue.",
              "format": "int32",
              "example": 1
            },
            "averageEnqueuedTime": {
              "type": "number",
              "description": "The Queue's average enqueue time in milli seconds.\ni.e total time in queue / number of calls that were queued",
              "format": "double",
              "example": 20349.12
            },
            "averageHandledTime": {
              "type": "number",
              "description": "The Queue's average handle time in milli seconds.\ni.e total time the call was connected / number of calls that were handled.\nNote :- This does not include wrap-up time",
              "format": "double",
              "example": 93729.01
            },
            "serviceLevelThresholdPercentage": {
              "type": "number",
              "description": "The Service Level threshold % is an aggregate percentage based on how many contacts out of\nthe total handled have met the service level value and gives an indication of the timely pick-up of contacts by agents.",
              "format": "double",
              "example": 25.34
            }
          },
          "description": "List of Queue statistics records retrieved according to query parameters.",
          "$$ref": "#/components/schemas/OutQueueStatistics"
        }
      }
    },
    "$$ref": "#/components/schemas/QueueApiResponse"
  }
  ```
- **`400`** — Validation Error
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
            "items": {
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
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
            "items": {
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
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
            "items": {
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`503`** — The service is currently unavailable to serve the requests

---

## 6. Data: Realtime

### 6.1 Realtime: Subscribe Realtime Notification

**Endpoint:** `POST /v1/realtime/subscribe`

Access this endpoint when the user has to register for a WebSocket Session to receive realtime events. Requires one of the following accepted registration scopes: `cjp:user` or `cloud-contact-center:pod_conv`. The `cjp-hybrid-conn:read` scope is also accepted when CCE authentication is enabled. Tokens with only admin or partner roles and no accepted registration scope are rejected.

#### Request Body Schema

```json
{
  "properties": {
    "isKeepAliveEnabled": {
      "description": "This represents that a json message {\\\"keepalive\\\":\\\"true\\\"} is expected over the websocket connection from Client. This should be sent periodically (usually 4s). If there are no keep-alive messages from the client for a period of 15 seconds, the server will drop the websocket.",
      "example": true,
      "default": true,
      "type": "boolean"
    },
    "clientType": {
      "description": "ClientType is used to identify a web application differently from other web applications. It is used to group connections together for a specific user coming from that specific web application.",
      "example": "ExtensiveSupervisoryDesktop",
      "default": "DefaultClient",
      "type": "string",
      "maxLength": 64,
      "minLength": 4
    },
    "allowMultiLogin": {
      "description": "This cannot be used without providing \\\"clientType\\\". When set to true, it informs the server to allow multiple logins for this user coming from the same clientType. Upto 10 multiple logins will be allowed.",
      "example": false,
      "default": false,
      "maxLength": 64,
      "minLength": 4,
      "type": "boolean"
    },
    "force": {
      "description": "When true, will drop a random connection and then subscribes if connections for a user exceed maximum limit. When allowMultiLogin is false and a multi-login is attempted, if set to true will drop all connections for that user of that clientType & then subscribes.",
      "example": false,
      "default": false,
      "maxLength": 64,
      "minLength": 4,
      "type": "boolean"
    }
  },
  "type": "object",
  "$$ref": "#/components/schemas/RealtimeRequest"
}
```

#### Responses

- **`200`** — OK
  ```json
  {
    "properties": {
      "webSocketUrl": {
        "description": "Url used by the client to setup websocket.",
        "example": "wss://api.wxcc-us1.cisco.com/v1/realtime/subscription/ExtensiveSupervisoryDesktop-ffffffac0f-39fa-4122-80d8-f2c2266e6391",
        "type": "string"
      },
      "subscriptionId": {
        "description": "Id used by client to subscribe to interested events.",
        "example": "ExtensiveSupervisoryDesktop-ffffffac0f-39fa-4122-80d8-f2c2266e6391",
        "type": "string"
      }
    },
    "required": [
      "webSocketUrl",
      "subscriptionId"
    ],
    "type": "object",
    "example": {
      "webSocketUrl": "wss://api.wxcc-us1.cisco.com/v1/realtime/subscription/ExtensiveSupervisoryDesktop-ffffffac0f-39fa-4122-80d8-f2c2266e6391",
      "subscriptionId": "ExtensiveSupervisoryDesktop-ffffffac0f-39fa-4122-80d8-f2c2266e6391"
    },
    "$$ref": "#/components/schemas/RealtimeResponse"
  }
  ```
- **`401`** — Unauthorized, Token is Invalid
- **`403`** — Forbidden Request
- **`500`** — Internal Server Error
- **`503`** — Service Unavailable

---

## 7. Data: Search

### 7.1 Search: Search

**Endpoint:** `POST /docs/api/v1/search/search`

---

## 8. Data: Search Metadata

### 8.1 Search Metadata: Get Search Metadata

**Endpoint:** `GET /search/v2/meta`

Returns schema metadata for the Webex Contact Center Search GraphQL API, describing supported queries, fields, nested structures, data types, filters, sorting options, grouping capabilities, and aggregation operations.

**Authentication & Authorization:**
- **Required Scopes:** `cjp:config` or `cjp:config_read`

An asterisk (*) in the rendered response schema indicates a required property.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `X-ORGANIZATION-ID` | `header` | `string` | No | Organization ID to use for this operation. If unspecified, inferred from token. Token must have permission to interact with this organization. |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes.  |

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "object",
    "description": "Schema metadata for the GraphQL queries and fields supported by the Search API. An asterisk (*) in the rendered response schema indicates a required property.",
    "required": [
      "queries"
    ],
    "properties": {
      "queries": {
        "type": "array",
        "description": "Required list of GraphQL query types and their nested fields.",
        "example": [],
        "items": {
          "type": "object",
          "required": [
            "name",
            "deprecated",
            "type",
            "systemField",
            "description",
            "fields"
          ],
          "properties": {
            "name": {
              "type": "string",
              "description": "GraphQL query or nested object field name.",
              "example": "task"
            },
            "deprecated": {
              "type": "boolean",
              "description": "Indicates whether the field is deprecated.",
              "example": false
            },
            "type": {
              "type": "object",
              "description": "GraphQL introspection type, including wrapped list and non-null types.",
              "example": {
                "name": "String",
                "kind": "SCALAR"
              },
              "required": [
                "kind"
              ],
              "properties": {
                "name": {
                  "type": "string",
                  "nullable": true,
                  "description": "GraphQL type name when present.",
                  "example": "String"
                },
                "kind": {
                  "type": "string",
                  "description": "GraphQL introspection type kind.",
                  "enum": [
                    "SCALAR",
                    "OBJECT",
                    "INTERFACE",
                    "UNION",
                    "ENUM",
                    "INPUT_OBJECT",
                    "LIST",
                    "NON_NULL"
                  ],
                  "example": "SCALAR"
                },
                "ofType": {
                  "$ref": "#/components/schemas/SearchMetadataGraphQLType",
                  "description": "Wrapped GraphQL type for list and non-null kinds.",
                  "example": {
                    "name": "String",
                    "kind": "SCALAR"
                  }
                }
              },
              "$$ref": "#/components/schemas/SearchMetadataGraphQLType"
            },
            "systemField": {
              "type": "boolean",
              "description": "Indicates whether the field is managed by the Search API.",
              "example": false
            },
            "description": {
              "type": "string",
              "nullable": true,
              "description": "Description from the GraphQL schema.",
              "example": "Represents the customer workflow for a contact session or a task."
            },
            "fields": {
              "type": "array",
              "description": "Nested objects and leaf fields.",
              "example": [],
              "items": {
                "$ref": "#/components/schemas/SearchMetadataElement"
              }
            }
          },
          "$$ref": "#/components/schemas/SearchMetadataObject"
        }
      }
    },
    "example": {
      "queries": [
        {
          "name": "task",
          "deprecated": false,
          "type": {
            "name": "Task",
            "kind": "OBJECT"
          },
          "systemField": false,
          "description": "Represents the customer workflow for a contact session or a task.",
          "fields": [
            {
              "name": "id",
              "deprecated": false,
              "type": {
                "name": "String",
                "kind": "SCALAR"
              },
              "systemField": false,
              "sortable": true,
              "fieldType": "SUMMARY",
              "filter": "filter",
              "groupBy": true,
              "description": "ID of the task.",
              "aggregation": {
                "aggregationType": "SUMMARY",
                "operations": [
                  "count",
                  "cardinality"
                ]
              }
            }
          ]
        }
      ]
    },
    "$$ref": "#/components/schemas/SearchMetadataResponse"
  }
  ```
- **`400`** — Validation Error
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. When specified in a request, it can be used for correlating events across services.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "description": "Application error code and one or more human-readable messages.",
        "example": {
          "key": "401",
          "message": [
            {
              "description": "Incorrect Credentials."
            }
          ]
        },
        "required": [
          "key",
          "message"
        ],
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "Human-readable explanations for the error.",
            "example": [
              {
                "description": "Incorrect Credentials."
              }
            ],
            "items": {
              "type": "object",
              "required": [
                "description"
              ],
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
    "example": {
      "trackingId": "GTWY_d8912880-1776-45cf-8839-0ad556052747",
      "error": {
        "key": "401",
        "message": [
          {
            "description": "Incorrect Credentials."
          }
        ]
      }
    },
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
        "description": "An opaque identifier for mapping protocol failures to service internal codes. When specified in a request, it can be used for correlating events across services.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "description": "Application error code and one or more human-readable messages.",
        "example": {
          "key": "401",
          "message": [
            {
              "description": "Incorrect Credentials."
            }
          ]
        },
        "required": [
          "key",
          "message"
        ],
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "Human-readable explanations for the error.",
            "example": [
              {
                "description": "Incorrect Credentials."
              }
            ],
            "items": {
              "type": "object",
              "required": [
                "description"
              ],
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
    "example": {
      "trackingId": "GTWY_d8912880-1776-45cf-8839-0ad556052747",
      "error": {
        "key": "401",
        "message": [
          {
            "description": "Incorrect Credentials."
          }
        ]
      }
    },
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`403`** — Forbidden
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "type": "object",
    "properties": {
      "trackingId": {
        "type": "string",
        "description": "An opaque identifier for mapping protocol failures to service internal codes. When specified in a request, it can be used for correlating events across services.",
        "example": "c1a4fcef-aee2-4dea-8977-29f594760552"
      },
      "error": {
        "type": "object",
        "description": "Application error code and one or more human-readable messages.",
        "example": {
          "key": "401",
          "message": [
            {
              "description": "Incorrect Credentials."
            }
          ]
        },
        "required": [
          "key",
          "message"
        ],
        "properties": {
          "key": {
            "type": "string",
            "description": "An application defined error code.",
            "example": "401"
          },
          "message": {
            "type": "array",
            "description": "Human-readable explanations for the error.",
            "example": [
              {
                "description": "Incorrect Credentials."
              }
            ],
            "items": {
              "type": "object",
              "required": [
                "description"
              ],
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
        },
        "$$ref": "#/components/schemas/ErrorDetails"
      }
    },
    "example": {
      "trackingId": "GTWY_d8912880-1776-45cf-8839-0ad556052747",
      "error": {
        "key": "401",
        "message": [
          {
            "description": "Incorrect Credentials."
          }
        ]
      }
    },
    "$$ref": "#/components/schemas/ApiErrorResponse"
  }
  ```
- **`503`** — The service is currently unavailable to serve the requests

---

## 9. Data: Subscriptions

### 9.1 Subscriptions: Delete Subscription

**Endpoint:** `DELETE /v1/subscriptions/{id}`

Deletes a subscription for a given subscription ID. Requires `cjp:config_write` scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `path` | `string` | Yes |  |
| `orgId` | `query` | `string` | No | Organization ID to be used for this operation. If unspecified, the Organization ID is inferred from the token. The token must have permissions to interact with the organization. |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes. If not provided, we will generate one for you. |

#### Responses

- **`204`** — No Content
- **`400`** — Validation Error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`403`** — Forbidden Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```

---

### 9.2 Subscriptions: Get Subscription

**Endpoint:** `GET /v1/subscriptions/{id}`

Retrieve a subscription for a given subscription ID. Requires `cjp:config_read` scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `path` | `string` | Yes |  |
| `orgId` | `query` | `string` | No | Organization ID to be used for this operation. If unspecified, the Organization ID is inferred from the token. The token must have permissions to interact with the organization. |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes. If not provided, we will generate one for you. |

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "orgId": {
            "type": "string",
            "description": "Organization ID used for this operation.",
            "format": "uuid",
            "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101"
          }
        },
        "$$ref": "#/components/schemas/Meta"
      },
      "data": {
        "required": [
          "createdBy",
          "createdTime",
          "destinationUrl",
          "eventTypes",
          "id",
          "lastUpdatedBy",
          "lastUpdatedTime",
          "name",
          "status"
        ],
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Subscription ID.",
            "format": "uuid",
            "example": "41e92806-331d-4802-bc12-674f92d4a6f7"
          },
          "name": {
            "maxLength": 64,
            "minLength": 4,
            "type": "string",
            "description": "Client-defined string naming the subscription.",
            "example": "My Integration's Subscription"
          },
          "description": {
            "maxLength": 1024,
            "type": "string",
            "description": "Client-defined string describing the subscription.",
            "example": "The subscription my integration uses to synchronize with WxCC"
          },
          "eventTypes": {
            "maxItems": 32,
            "minItems": 1,
            "type": "array",
            "description": "Types of events to which the subscription will listen.",
            "example": [
              "agent:login",
              "agent:logout"
            ],
            "items": {
              "type": "string"
            }
          },
          "destinationUrl": {
            "type": "string",
            "description": "URL to which webhooks will be posted. Must be HTTPS on an IANA-listed top-level domain name (e.g. .com) with a path (at least /). No query parameters, userinfo, non-443 ports, or fragments allowed. We do not treat this field as sensitive data, so do not use secrets in this URL such as tokens or API keys.",
            "format": "uri",
            "example": "https://www.cisco.com/"
          },
          "createdTime": {
            "type": "integer",
            "description": "Time when subscription was created (epoch milliseconds).",
            "format": "int64",
            "example": 1591702170000
          },
          "createdBy": {
            "type": "string",
            "description": "Email address of the user who created the subscription.",
            "format": "email",
            "example": "example@example.com"
          },
          "status": {
            "type": "string",
            "description": "Status of the subscription. Can be \"active\" or \"inactive\". The system may change the status to \"inactive\" in error scenarios.",
            "example": "active",
            "enum": [
              "active",
              "inactive"
            ]
          },
          "lastUpdatedTime": {
            "type": "integer",
            "description": "Time when the subscription was last updated (epoch milliseconds).",
            "format": "int64",
            "example": 1591702170000
          },
          "lastUpdatedBy": {
            "type": "string",
            "description": "Email address of the user who updated the subscription most recently.",
            "format": "email",
            "example": "example@example.com"
          }
        },
        "$$ref": "#/components/schemas/SubscriptionResponse"
      }
    },
    "$$ref": "#/components/schemas/SubscriptionApiResponse"
  }
  ```
- **`400`** — Validation Error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`403`** — Forbidden Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```

---

### 9.3 Subscriptions: List Event Types

**Endpoint:** `GET /v1/event-types`

Retrieve all available event types for an organization. Requires `cjp:config_read` scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `query` | `string` | No | Organization ID to be used for this operation. If unspecified, the Organization ID is inferred from the token. The token must have permissions to interact with the organization. |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes. If not provided, we will generate one for you. |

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
      "data": {
        "type": "array",
        "items": {
          "required": [
            "action",
            "name",
            "resource"
          ],
          "type": "object",
          "properties": {
            "name": {
              "maxLength": 64,
              "minLength": 4,
              "type": "string",
              "description": "The name of the event type. Consists of the resource and the action which occurred on it, separated by a colon. Use when registering a subscription.",
              "example": "agent:login"
            },
            "resource": {
              "maxLength": 64,
              "minLength": 4,
              "type": "string",
              "description": "The resource to which the event type belongs.",
              "example": "agent"
            },
            "action": {
              "maxLength": 64,
              "minLength": 4,
              "type": "string",
              "description": "The action being taken on the resource in the event.",
              "example": "login"
            }
          },
          "$$ref": "#/components/schemas/EventTypesResponse"
        }
      },
      "meta": {
        "type": "object",
        "properties": {
          "orgId": {
            "type": "string",
            "description": "Organization ID used for this operation.",
            "format": "uuid",
            "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101"
          }
        },
        "$$ref": "#/components/schemas/Meta"
      }
    },
    "$$ref": "#/components/schemas/EventTypesApiListResponse"
  }
  ```
- **`400`** — Validation Error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`403`** — Forbidden Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```

---

### 9.4 Subscriptions: List Subscriptions

**Endpoint:** `GET /v1/subscriptions`

Retrieve all subscriptions for a given organization. Requires `cjp:config_read` scope.


 Note: In the response JSON, the 'data' field only contains V1 based subscriptions, while the field 'meta.subscriptionCount' provides the total count encompassing all the created subscriptions in the organization.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `query` | `string` | No | Organization ID to be used for this operation. If unspecified, the Organization ID is inferred from the token. The token must have permissions to interact with the organization. |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes. If not provided, we will generate one for you. |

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
      "data": {
        "type": "array",
        "items": {
          "required": [
            "createdBy",
            "createdTime",
            "destinationUrl",
            "eventTypes",
            "id",
            "lastUpdatedBy",
            "lastUpdatedTime",
            "name",
            "status"
          ],
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "description": "Subscription ID.",
              "format": "uuid",
              "example": "41e92806-331d-4802-bc12-674f92d4a6f7"
            },
            "name": {
              "maxLength": 64,
              "minLength": 4,
              "type": "string",
              "description": "Client-defined string naming the subscription.",
              "example": "My Integration's Subscription"
            },
            "description": {
              "maxLength": 1024,
              "type": "string",
              "description": "Client-defined string describing the subscription.",
              "example": "The subscription my integration uses to synchronize with WxCC"
            },
            "eventTypes": {
              "maxItems": 32,
              "minItems": 1,
              "type": "array",
              "description": "Types of events to which the subscription will listen.",
              "example": [
                "agent:login",
                "agent:logout"
              ],
              "items": {
                "type": "string"
              }
            },
            "destinationUrl": {
              "type": "string",
              "description": "URL to which webhooks will be posted. Must be HTTPS on an IANA-listed top-level domain name (e.g. .com) with a path (at least /). No query parameters, userinfo, non-443 ports, or fragments allowed. We do not treat this field as sensitive data, so do not use secrets in this URL such as tokens or API keys.",
              "format": "uri",
              "example": "https://www.cisco.com/"
            },
            "createdTime": {
              "type": "integer",
              "description": "Time when subscription was created (epoch milliseconds).",
              "format": "int64",
              "example": 1591702170000
            },
            "createdBy": {
              "type": "string",
              "description": "Email address of the user who created the subscription.",
              "format": "email",
              "example": "example@example.com"
            },
            "status": {
              "type": "string",
              "description": "Status of the subscription. Can be \"active\" or \"inactive\". The system may change the status to \"inactive\" in error scenarios.",
              "example": "active",
              "enum": [
                "active",
                "inactive"
              ]
            },
            "lastUpdatedTime": {
              "type": "integer",
              "description": "Time when the subscription was last updated (epoch milliseconds).",
              "format": "int64",
              "example": 1591702170000
            },
            "lastUpdatedBy": {
              "type": "string",
              "description": "Email address of the user who updated the subscription most recently.",
              "format": "email",
              "example": "example@example.com"
            }
          },
          "$$ref": "#/components/schemas/SubscriptionResponse"
        }
      },
      "meta": {
        "type": "object",
        "properties": {
          "orgId": {
            "type": "string",
            "description": "Organization ID used for this operation.",
            "format": "uuid",
            "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101"
          },
          "subscriptionLimit": {
            "type": "integer",
            "description": "Subscription limit for this organization.",
            "format": "int32",
            "example": 8
          },
          "subscriptionCount": {
            "type": "integer",
            "description": "Current subscription count for this organization.",
            "format": "int32",
            "example": 2
          }
        },
        "$$ref": "#/components/schemas/MetaSubInfo"
      }
    },
    "$$ref": "#/components/schemas/SubscriptionApiListResponse"
  }
  ```
- **`400`** — Validation Error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`403`** — Forbidden Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```

---

### 9.5 Subscriptions: Register Subscription

**Endpoint:** `POST /v1/subscriptions`

Create a subscription which would allow consumers to listen to events. If creating a subscription causes the org-level limit to be exceeded, the subscription registration will be denied. Requires `cjp:config_write` scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes. If not provided, we will generate one for you. |

#### Request Body Schema

```json
{
  "required": [
    "destinationUrl",
    "eventTypes",
    "name"
  ],
  "type": "object",
  "properties": {
    "name": {
      "maxLength": 64,
      "minLength": 4,
      "type": "string",
      "description": "Client-defined string naming the subscription.",
      "example": "My Integration's Subscription"
    },
    "description": {
      "maxLength": 1024,
      "minLength": 0,
      "type": "string",
      "description": "Client-defined string describing the subscription.",
      "example": "The subscription my integration uses to synchronize with WxCC"
    },
    "eventTypes": {
      "maxItems": 32,
      "minItems": 1,
      "type": "array",
      "description": "Types of events to which the subscription will listen.",
      "example": [
        "agent:login",
        "agent:logout"
      ],
      "items": {
        "type": "string"
      }
    },
    "destinationUrl": {
      "pattern": "^(https?)://.*$",
      "type": "string",
      "description": "URL to which webhooks will be posted. Must be HTTPS on an IANA-listed top-level domain name (e.g. .com) with a path (at least /). No query parameters, userinfo, non-443 ports, or fragments allowed. We do not treat this field as sensitive data, so do not use secrets in this URL such as tokens or API keys.",
      "format": "uri",
      "example": "https://www.cisco.com/"
    },
    "secret": {
      "maxLength": 256,
      "minLength": 32,
      "type": "string",
      "description": "Secret string used to sign payloads sent to the destination URL.",
      "example": "my-32-plus-character-long-secret"
    },
    "orgId": {
      "type": "string",
      "description": "Organization ID to be used for this operation. If unspecified, the Organization ID is inferred from the token. The token must have permission to interact with the organization.",
      "format": "uuid",
      "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101"
    }
  },
  "$$ref": "#/components/schemas/SubscriptionRequest"
}
```

#### Responses

- **`201`** — Created
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "orgId": {
            "type": "string",
            "description": "Organization ID used for this operation.",
            "format": "uuid",
            "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101"
          },
          "subscriptionLimit": {
            "type": "integer",
            "description": "Subscription limit for this organization.",
            "format": "int32",
            "example": 8
          },
          "subscriptionCount": {
            "type": "integer",
            "description": "Current subscription count for this organization.",
            "format": "int32",
            "example": 2
          }
        },
        "$$ref": "#/components/schemas/MetaSubInfo"
      },
      "data": {
        "required": [
          "createdBy",
          "createdTime",
          "destinationUrl",
          "eventTypes",
          "id",
          "lastUpdatedBy",
          "lastUpdatedTime",
          "name",
          "status"
        ],
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Subscription ID.",
            "format": "uuid",
            "example": "41e92806-331d-4802-bc12-674f92d4a6f7"
          },
          "name": {
            "maxLength": 64,
            "minLength": 4,
            "type": "string",
            "description": "Client-defined string naming the subscription.",
            "example": "My Integration's Subscription"
          },
          "description": {
            "maxLength": 1024,
            "type": "string",
            "description": "Client-defined string describing the subscription.",
            "example": "The subscription my integration uses to synchronize with WxCC"
          },
          "eventTypes": {
            "maxItems": 32,
            "minItems": 1,
            "type": "array",
            "description": "Types of events to which the subscription will listen.",
            "example": [
              "agent:login",
              "agent:logout"
            ],
            "items": {
              "type": "string"
            }
          },
          "destinationUrl": {
            "type": "string",
            "description": "URL to which webhooks will be posted. Must be HTTPS on an IANA-listed top-level domain name (e.g. .com) with a path (at least /). No query parameters, userinfo, non-443 ports, or fragments allowed. We do not treat this field as sensitive data, so do not use secrets in this URL such as tokens or API keys.",
            "format": "uri",
            "example": "https://www.cisco.com/"
          },
          "createdTime": {
            "type": "integer",
            "description": "Time when subscription was created (epoch milliseconds).",
            "format": "int64",
            "example": 1591702170000
          },
          "createdBy": {
            "type": "string",
            "description": "Email address of the user who created the subscription.",
            "format": "email",
            "example": "example@example.com"
          },
          "status": {
            "type": "string",
            "description": "Status of the subscription. Can be \"active\" or \"inactive\". The system may change the status to \"inactive\" in error scenarios.",
            "example": "active",
            "enum": [
              "active",
              "inactive"
            ]
          },
          "lastUpdatedTime": {
            "type": "integer",
            "description": "Time when the subscription was last updated (epoch milliseconds).",
            "format": "int64",
            "example": 1591702170000
          },
          "lastUpdatedBy": {
            "type": "string",
            "description": "Email address of the user who updated the subscription most recently.",
            "format": "email",
            "example": "example@example.com"
          }
        },
        "$$ref": "#/components/schemas/SubscriptionResponse"
      }
    },
    "$$ref": "#/components/schemas/SubscriptionCreateApiResponse"
  }
  ```
- **`400`** — Validation Error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`403`** — Forbidden Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```

---

### 9.6 Subscriptions: Update Subscription

**Endpoint:** `PATCH /v1/subscriptions/{id}`

Updates some of the properties in a subscription, for a given subscription ID. Requires `cjp:config_write` scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `path` | `string` | Yes |  |
| `TrackingId` | `header` | `string` | No | Tracking ID to use for this operation, for traceability, debugging, and error reporting purposes. If not provided, we will generate one for you. |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "description": {
      "maxLength": 1024,
      "minLength": 0,
      "type": "string",
      "description": "Client-defined string describing the subscription.",
      "example": "The subscription my integration uses to synchronize with WxCC"
    },
    "eventTypes": {
      "maxItems": 32,
      "minItems": 1,
      "type": "array",
      "description": "Types of events to which the subscription will listen.",
      "example": [
        "agent:login",
        "agent:logout"
      ],
      "items": {
        "type": "string"
      }
    },
    "destinationUrl": {
      "pattern": "^(https?)://.*$",
      "type": "string",
      "description": "URL to which webhooks will be posted. Must be HTTPS on an IANA-listed top-level domain name (e.g. .com) with a path (at least /). No query parameters, userinfo, non-443 ports, or fragments allowed. We do not treat this field as sensitive data, so do not use secrets in this URL such as tokens or API keys.",
      "format": "uri",
      "example": "https://www.cisco.com/"
    },
    "status": {
      "pattern": "(active|inactive)",
      "type": "string",
      "description": "Status of the subscription. Can be \"active\" or \"inactive\". The system may change the status to \"inactive\" in error scenarios.",
      "example": "inactive",
      "enum": [
        "active",
        "inactive"
      ]
    },
    "secret": {
      "maxLength": 256,
      "minLength": 32,
      "type": "string",
      "description": "Secret string used to sign payloads sent to the destination URL.",
      "example": "my-32-plus-character-long-secret"
    },
    "orgId": {
      "type": "string",
      "description": "Organization ID to be used for this operation. If unspecified, the Organization ID is inferred from the token. The token must have permission to interact with the organization.",
      "format": "uuid",
      "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101"
    }
  },
  "$$ref": "#/components/schemas/SubscriptionRequestUpdate"
}
```

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "orgId": {
            "type": "string",
            "description": "Organization ID used for this operation.",
            "format": "uuid",
            "example": "97cdbf45-ebe2-4687-8341-44d5c7abf101"
          }
        },
        "$$ref": "#/components/schemas/Meta"
      },
      "data": {
        "required": [
          "createdBy",
          "createdTime",
          "destinationUrl",
          "eventTypes",
          "id",
          "lastUpdatedBy",
          "lastUpdatedTime",
          "name",
          "status"
        ],
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Subscription ID.",
            "format": "uuid",
            "example": "41e92806-331d-4802-bc12-674f92d4a6f7"
          },
          "name": {
            "maxLength": 64,
            "minLength": 4,
            "type": "string",
            "description": "Client-defined string naming the subscription.",
            "example": "My Integration's Subscription"
          },
          "description": {
            "maxLength": 1024,
            "type": "string",
            "description": "Client-defined string describing the subscription.",
            "example": "The subscription my integration uses to synchronize with WxCC"
          },
          "eventTypes": {
            "maxItems": 32,
            "minItems": 1,
            "type": "array",
            "description": "Types of events to which the subscription will listen.",
            "example": [
              "agent:login",
              "agent:logout"
            ],
            "items": {
              "type": "string"
            }
          },
          "destinationUrl": {
            "type": "string",
            "description": "URL to which webhooks will be posted. Must be HTTPS on an IANA-listed top-level domain name (e.g. .com) with a path (at least /). No query parameters, userinfo, non-443 ports, or fragments allowed. We do not treat this field as sensitive data, so do not use secrets in this URL such as tokens or API keys.",
            "format": "uri",
            "example": "https://www.cisco.com/"
          },
          "createdTime": {
            "type": "integer",
            "description": "Time when subscription was created (epoch milliseconds).",
            "format": "int64",
            "example": 1591702170000
          },
          "createdBy": {
            "type": "string",
            "description": "Email address of the user who created the subscription.",
            "format": "email",
            "example": "example@example.com"
          },
          "status": {
            "type": "string",
            "description": "Status of the subscription. Can be \"active\" or \"inactive\". The system may change the status to \"inactive\" in error scenarios.",
            "example": "active",
            "enum": [
              "active",
              "inactive"
            ]
          },
          "lastUpdatedTime": {
            "type": "integer",
            "description": "Time when the subscription was last updated (epoch milliseconds).",
            "format": "int64",
            "example": 1591702170000
          },
          "lastUpdatedBy": {
            "type": "string",
            "description": "Email address of the user who updated the subscription most recently.",
            "format": "email",
            "example": "example@example.com"
          }
        },
        "$$ref": "#/components/schemas/SubscriptionResponse"
      }
    },
    "$$ref": "#/components/schemas/SubscriptionApiResponse"
  }
  ```
- **`400`** — Validation Error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`401`** — Unauthorized Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`403`** — Forbidden Operation
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```
- **`500`** — An Unexpected Error Occurred
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "error": {
        "required": [
          "key"
        ],
        "type": "object",
        "properties": {
          "key": {
            "type": "integer",
            "description": "Status code of error.",
            "format": "int32",
            "example": 400
          },
          "message": {
            "type": "array",
            "items": {
              "required": [
                "description"
              ],
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Message detailing an error discovered during request processing.",
                  "example": "Body is invalid JSON."
                }
              },
              "$$ref": "#/components/schemas/FieldValidationError"
            }
          }
        },
        "$$ref": "#/components/schemas/Error"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged, provided in request header or autogenerated. Please provide if opening a support case.",
        "example": "NOTIFS_9bcdc696-57fa-4e91-b5aa-57a66a347c23"
      }
    },
    "$$ref": "#/components/schemas/ErrorResult"
  }
  ```

---

## 10. Data: Usage Reports

### 10.1 Usage Reports: Create usage report

**Endpoint:** `POST /v1/usage-reports`

Creates a new usage report for the specified organization, resource type,
and date range. The report is generated asynchronously in the background.

A single **usage report (reportId)** is always created for each request.
Depending on the requested date range, the report may contain **one or more
report files**, each representing a sub-range of the overall time period.

When the requested date range spans **more than 30 days**, the overall range
is **automatically split by natural calendar months**, and **multiple report
files** are generated under the same report.

**Examples:**

- Requested range: **`2025-12-23`** ~ **`2026-03-20`**
  - Generated result:
    - Report ID: single report
    - Report files:
      - **`2025-12-23`** ~ **`2025-12-31`**
      - **`2026-01-01`** ~ **`2026-01-31`**
      - **`2026-02-01`** ~ **`2026-02-28`**
      - **`2026-03-01`** ~ **`2026-03-20`**
- Requested range: **`2025-12-23`** ~ **`2026-01-21`**
  - Generated result:
    - Report ID: single report
    - Report files:
      - **`2025-12-23`** ~ **`2026-01-21`**

**Concurrent file-generation limit:**

- The concurrency check is calculated by **report file**, not by usage report or `reportId`.
- Each item in `reportFiles[]` requires a separate file-generation task and counts as one
  active task while it is `queued` or `in progress`. Tasks in terminal states no longer
  count toward the limit.
- At request time, the service counts all active report-file generation tasks for the same
  organization across all reports. A report with four active files and another report with
  three active files count as **7 active tasks**, not 2 reports.
- The service checks the existing active task count **before creating the new report**.
  If this count is below 10, the request passes this concurrency check even when the new
  report creates enough files to bring the total above 10. The new report's files are
  not added to the count used for this check.

**Example:**

- Requested range: **`2025-01-01`** ~ **`2025-12-31`**
  - Existing active file-generation tasks: **0**
  - Generated result:
    - Request: **accepted**
    - Report ID: single report
    - Report files: **12 monthly report files**, one per calendar month
    - File-generation tasks created: **12**
    - Active tasks after creation: **12**, exceeding the threshold of 10
  - Subsequent report creation requests:
    - Existing active tasks **10 or more**: rejected with **HTTP 429**
    - Existing active tasks **below 10**: allowed by the concurrency check

#### Request Body Schema

```json
{
  "type": "object",
  "description": "Request payload to create a usage report for a specific resource type and date range.",
  "properties": {
    "resourceType": {
      "type": "string",
      "description": "Type of resource this report contains.",
      "example": "ContactSessionRecord"
    },
    "startDate": {
      "type": "string",
      "description": "Report start date (inclusive), in yyyy-MM-dd format.",
      "example": "2025-01-01"
    },
    "endDate": {
      "type": "string",
      "description": "Report end date (exclusive), in yyyy-MM-dd format.",
      "example": "2025-01-31"
    }
  },
  "example": {
    "resourceType": "ContactSessionRecord",
    "startDate": "2025-01-01",
    "endDate": "2025-01-31"
  },
  "$$ref": "#/components/schemas/CCUsageReportRequest"
}
```

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "array",
    "items": {
      "type": "object",
      "description": "Response returned after successfully creating a usage report.",
      "properties": {
        "reportId": {
          "type": "string",
          "description": "Unique report ID (UUID without hyphens). Use this ID to get the report status and generated file list. Do not use reportId to download files; use each file's fileId instead.",
          "example": "550e8400e29b41d4a716446655440000"
        },
        "createdTime": {
          "type": "string",
          "description": "Report creation timestamp in ISO 8601 format.",
          "example": "2026-02-01T09:31:04Z"
        }
      },
      "example": {
        "reportId": "550e8400e29b41d4a716446655440000",
        "createdTime": "2026-02-01T09:31:04Z"
      },
      "$$ref": "#/components/schemas/CreateCCUsageReportResponse"
    },
    "example": [
      {
        "reportId": "550e8400e29b41d4a716446655440000",
        "createdTime": "2026-02-01T09:31:04Z"
      }
    ]
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`429`** — Too Many Requests: The organization already has 10 or more active report-file generation tasks before this request. The limit is calculated from report files whose generation tasks are queued or in progress, not from the number of reports or reportIds. If the existing count is below 10, the request passes this concurrency check even if its new files bring the total above 10.
- **`500`** — Internal Server Error: Something went wrong on the server
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 10.2 Usage Reports: Delete usage report

**Endpoint:** `DELETE /v1/usage-reports/{reportId}`

Deletes the specified usage report and its associated file. This operation cannot be undone.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `reportId` | `path` | `string` | Yes | Usage report ID |

#### Responses

- **`204`** — OK
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`500`** — Internal Server Error: Something went wrong on the server
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 10.3 Usage Reports: Download usage report file

**Endpoint:** `GET /v1/usage-reports/{fileId}/download`

Downloads one completed report file as a binary stream.

Use the `fileId` returned in the report's `reportFiles` array. A `reportId` identifies the overall report and cannot be used with this endpoint. Usage Reports can cover up to 36 months of raw data, so large date ranges may be split into one file per calendar month. This keeps individual compressed files more manageable and avoids requiring customers to download a single very large file. If a report contains multiple files, call this endpoint once for each `fileId`.

Passing a `reportId` to this endpoint returns `404` because the path parameter expects a file-level identifier.

The Developer Portal may not handle binary downloads reliably. Use Postman, curl, or a programmatic API client to download the file.

**Note:** Both file and download URLs expire 7 days after report completion.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `fileId` | `path` | `string` | Yes | ID of the specific report file to download. Use fileId, not reportId. |

#### Responses

- **`200`** — Binary stream containing the generated CSV report file
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`404`** — The URI requested is invalid or the resource requested, such as a report does not exist. Also returned when the requested format is not supported by the requested method.
- **`429`** — Too Many Requests: Too many download times
- **`500`** — Internal Server Error: Something went wrong on the server
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 10.4 Usage Reports: Get available resource types

**Endpoint:** `GET /v1/usage-reports/resource-types`

Returns the list of available resource types that can be used for report generation, along with available data dates.

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "array",
    "items": {
      "type": "object",
      "description": "Describes a resource type that can be used to generate usage reports.",
      "properties": {
        "resourceType": {
          "type": "string",
          "description": "Technical identifier for the resource type.",
          "example": "ContactSessionRecord"
        },
        "displayName": {
          "type": "string",
          "description": "Human-readable name of the resource type.",
          "example": "Contact Session Record"
        },
        "description": {
          "type": "string",
          "description": "Description of the data contained in this resource type.",
          "example": "Detailed records of all contact sessions including call details, queue times, and outcomes."
        },
        "dataStartDate": {
          "type": "string",
          "description": "Earliest date for which data is available.",
          "example": "2023-01-01"
        },
        "dataEndDate": {
          "type": "string",
          "description": "Latest date for which data is available.",
          "example": "2025-01-31"
        }
      },
      "example": {
        "resourceType": "ContactSessionRecord",
        "displayName": "Contact Session Record",
        "description": "Detailed records of all contact sessions including call details, queue times, and outcomes.",
        "dataStartDate": "2023-01-01",
        "dataEndDate": "2025-01-31"
      },
      "$$ref": "#/components/schemas/CCUsageReportResourceType"
    },
    "example": [
      {
        "resourceType": "ContactSessionRecord",
        "displayName": "Contact Session Record",
        "description": "Detailed records of all contact sessions including call details, queue times, and outcomes.",
        "dataStartDate": "2023-01-01",
        "dataEndDate": "2025-01-31"
      }
    ]
  }
  ```
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`500`** — Internal Server Error: Something went wrong on the server
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 10.5 Usage Reports: Get usage report details

**Endpoint:** `GET /v1/usage-reports/{reportId}`

Retrieves detailed information for a specific usage report.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `reportId` | `path` | `string` | Yes | Usage report ID |

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "object",
    "properties": {
      "reportId": {
        "type": "string",
        "description": "Unique report ID (UUID without hyphens). A single usage report may contain multiple report files, especially for long date ranges that are split by calendar month. Use reportId to get or delete the report. Use each report file's fileId to download that file.",
        "example": "550e8400e29b41d4a716446655440000",
        "pattern": "^[0-9a-f]{32}$"
      },
      "resourceType": {
        "type": "string",
        "description": "Type of resource this usage report contains.",
        "example": "ContactSessionRecord"
      },
      "orgId": {
        "type": "string",
        "description": "Organization ID whose data is included in this report file.",
        "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "status": {
        "type": "string",
        "description": "Overall status of the usage report.\n\nThis status represents the aggregated state of all report files\ngenerated under this report. A report may contain multiple files,\neach with its own individual status.\n\nTypical rules:\n- queued\uff1aAll report files are pending\n- in progress: At least one report file is still being processed\n- completed: All report files have completed successfully\n- failed: All report files failed\n",
        "enum": [
          "queued",
          "in progress",
          "completed",
          "failed"
        ],
        "example": "completed"
      },
      "createdTime": {
        "type": "string",
        "description": "Timestamp when the usage report was created, in ISO 8601 format.",
        "example": "2026-02-01T09:31:04Z"
      },
      "completedTime": {
        "type": "string",
        "description": "Timestamp when the all usage report files were completed, in ISO 8601 format. ",
        "example": "2026-02-01T10:15:30Z"
      },
      "expiryTime": {
        "type": "string",
        "description": "Expiration time of the usage report, in ISO 8601 format.\n\nAfter this timestamp, the entire usage report will be permanently deleted,\nincluding all associated report files. Once expired, the report and its\nfiles can no longer be queried or downloaded.\n\nThe report expiration time is typically 7 days after the report was completed.\n",
        "example": "2026-02-08T10:15:30Z"
      },
      "reportFiles": {
        "type": "array",
        "description": "List of report files generated for this usage report.\n\nDepending on the requested date range, the report may contain one or more\nreport files.\n\nWhen the requested date range spans more than 30 days, the overall range\nis automatically split by natural calendar months. Each report file\nrepresents one such time slice within the original requested range.\n\nReport files are processed independently and may have different statuses.\nThe overall report status is derived from the statuses of these files.\n",
        "example": [
          {
            "startDate": "2025-12-23",
            "endDate": "2025-12-31",
            "status": "completed",
            "fileId": "0f49a30b66f9415382ce2251f2ee194d",
            "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2025-12-23_2025-12-31.csv",
            "fileSize": 102400,
            "checksum": "a1b2c3d4e5f67890",
            "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/0f49a30b66f9415382ce2251f2ee194d/download"
          },
          {
            "startDate": "2026-01-01",
            "endDate": "2026-01-22",
            "status": "completed",
            "fileId": "782ae11e495b4b6d9c6a9d9a2469e7c4",
            "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2026-01-01_2026-01-22.csv",
            "fileSize": 204800,
            "checksum": "b1c2d3e4f5a67890",
            "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/782ae11e495b4b6d9c6a9d9a2469e7c4/download"
          }
        ],
        "items": {
          "type": "object",
          "properties": {
            "startDate": {
              "type": "string",
              "description": "Report file start date (inclusive), in yyyy-MM-dd format.",
              "example": "2025-01-01"
            },
            "endDate": {
              "type": "string",
              "description": "Report file end date (exclusive), in yyyy-MM-dd format.",
              "example": "2025-01-31"
            },
            "status": {
              "type": "string",
              "description": "Current status of this report file.\n\nEach report file represents a specific time range within the\noverall usage report. File statuses are independent from\neach other and may differ within the same report.\n\nPossible values:\n- queued: File generation is pending\n- in progress: File is currently being generated\n- completed: File has been generated successfully and is available for download\n- failed: File generation failed\n",
              "enum": [
                "queued",
                "in progress",
                "completed",
                "failed"
              ],
              "example": "completed"
            },
            "fileId": {
              "type": "string",
              "description": "Unique file ID (UUID without hyphens). Use this ID with the Download Usage Report File API to download this individual generated file.",
              "example": "0f49a30b66f9415382ce2251f2ee194d",
              "pattern": "^[0-9a-f]{32}$"
            },
            "fileName": {
              "type": "string",
              "description": "Name of the generated CSV file. Format: resourceType_reportId_orgId_startDate_endDate.csv",
              "example": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2025-01-01_2025-01-31.csv"
            },
            "fileSize": {
              "type": "integer",
              "format": "int64",
              "description": "Size of the generated file in bytes. Available only when the file status is completed.",
              "example": 102400
            },
            "checksum": {
              "type": "string",
              "description": "MD5 checksum of the generated file for integrity verification. Available only when the file status is completed.",
              "example": "a1b2c3d4e5f67890"
            },
            "downloadUrl": {
              "type": "string",
              "description": "Customer-facing API Gateway download URL for this individual file. Available only when the file status is completed. The URL contains the fileId, not the reportId, and still requires authorization.",
              "example": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/0f49a30b66f9415382ce2251f2ee194d/download"
            }
          },
          "$$ref": "#/components/schemas/CCUsageReportFile"
        }
      }
    },
    "example": {
      "reportId": "550e8400e29b41d4a716446655440000",
      "resourceType": "ContactSessionRecord",
      "orgId": "1eb65fdf-9643-417f-9974-ad72cae0e10f",
      "status": "completed",
      "createdTime": "2026-01-22T09:31:04Z",
      "completedTime": "2026-01-22T10:15:30Z",
      "expiryTime": "2026-01-29T10:15:30Z",
      "reportFiles": [
        {
          "startDate": "2025-12-23",
          "endDate": "2025-12-31",
          "status": "completed",
          "fileId": "0f49a30b66f9415382ce2251f2ee194d",
          "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2025-12-23_2025-12-31.csv",
          "fileSize": 102400,
          "checksum": "a1b2c3d4e5f67890",
          "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/0f49a30b66f9415382ce2251f2ee194d/download"
        },
        {
          "startDate": "2026-01-01",
          "endDate": "2026-01-22",
          "status": "completed",
          "fileId": "782ae11e495b4b6d9c6a9d9a2469e7c4",
          "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2026-01-01_2026-01-22.csv",
          "fileSize": 204800,
          "checksum": "b1c2d3e4f5a67890",
          "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/782ae11e495b4b6d9c6a9d9a2469e7c4/download"
        }
      ]
    },
    "$$ref": "#/components/schemas/CCUsageReport"
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`404`** — The URI requested is invalid or the resource requested, such as a report does not exist. Also returned when the requested format is not supported by the requested method.
- **`500`** — Internal Server Error: Something went wrong on the server
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---

### 10.6 Usage Reports: List usage reports

**Endpoint:** `GET /v1/usage-reports`

Retrieves a list of usage reports for the organization. Supports optional filtering by resource type and creation date range.

Each report has a `reportId` and may contain one or more generated files in `reportFiles[]`. For long date ranges, the service can split results by calendar month to avoid creating a single very large download. For example, a 12-month report can return up to 12 report files, and a 36-month report can return up to 36 report files.

Use `reportId` to retrieve the overall report status, list the generated files, or delete the report. Use each file's `fileId` or `downloadUrl` to download that specific file. The download API does not accept `reportId`.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `resourceType` | `query` | `string` | No | Filter by resource type |
| `createdAfter` | `query` | `string` | No | Filter reports created after this timestamp (ISO 8601 format) |
| `createdBefore` | `query` | `string` | No | Filter reports created before this timestamp (ISO 8601 format) |

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "reportId": {
          "type": "string",
          "description": "Unique report ID (UUID without hyphens). A single usage report may contain multiple report files, especially for long date ranges that are split by calendar month. Use reportId to get or delete the report. Use each report file's fileId to download that file.",
          "example": "550e8400e29b41d4a716446655440000",
          "pattern": "^[0-9a-f]{32}$"
        },
        "resourceType": {
          "type": "string",
          "description": "Type of resource this usage report contains.",
          "example": "ContactSessionRecord"
        },
        "orgId": {
          "type": "string",
          "description": "Organization ID whose data is included in this report file.",
          "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "status": {
          "type": "string",
          "description": "Overall status of the usage report.\n\nThis status represents the aggregated state of all report files\ngenerated under this report. A report may contain multiple files,\neach with its own individual status.\n\nTypical rules:\n- queued\uff1aAll report files are pending\n- in progress: At least one report file is still being processed\n- completed: All report files have completed successfully\n- failed: All report files failed\n",
          "enum": [
            "queued",
            "in progress",
            "completed",
            "failed"
          ],
          "example": "completed"
        },
        "createdTime": {
          "type": "string",
          "description": "Timestamp when the usage report was created, in ISO 8601 format.",
          "example": "2026-02-01T09:31:04Z"
        },
        "completedTime": {
          "type": "string",
          "description": "Timestamp when the all usage report files were completed, in ISO 8601 format. ",
          "example": "2026-02-01T10:15:30Z"
        },
        "expiryTime": {
          "type": "string",
          "description": "Expiration time of the usage report, in ISO 8601 format.\n\nAfter this timestamp, the entire usage report will be permanently deleted,\nincluding all associated report files. Once expired, the report and its\nfiles can no longer be queried or downloaded.\n\nThe report expiration time is typically 7 days after the report was completed.\n",
          "example": "2026-02-08T10:15:30Z"
        },
        "reportFiles": {
          "type": "array",
          "description": "List of report files generated for this usage report.\n\nDepending on the requested date range, the report may contain one or more\nreport files.\n\nWhen the requested date range spans more than 30 days, the overall range\nis automatically split by natural calendar months. Each report file\nrepresents one such time slice within the original requested range.\n\nReport files are processed independently and may have different statuses.\nThe overall report status is derived from the statuses of these files.\n",
          "example": [
            {
              "startDate": "2025-12-23",
              "endDate": "2025-12-31",
              "status": "completed",
              "fileId": "0f49a30b66f9415382ce2251f2ee194d",
              "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2025-12-23_2025-12-31.csv",
              "fileSize": 102400,
              "checksum": "a1b2c3d4e5f67890",
              "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/0f49a30b66f9415382ce2251f2ee194d/download"
            },
            {
              "startDate": "2026-01-01",
              "endDate": "2026-01-22",
              "status": "completed",
              "fileId": "782ae11e495b4b6d9c6a9d9a2469e7c4",
              "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2026-01-01_2026-01-22.csv",
              "fileSize": 204800,
              "checksum": "b1c2d3e4f5a67890",
              "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/782ae11e495b4b6d9c6a9d9a2469e7c4/download"
            }
          ],
          "items": {
            "type": "object",
            "properties": {
              "startDate": {
                "type": "string",
                "description": "Report file start date (inclusive), in yyyy-MM-dd format.",
                "example": "2025-01-01"
              },
              "endDate": {
                "type": "string",
                "description": "Report file end date (exclusive), in yyyy-MM-dd format.",
                "example": "2025-01-31"
              },
              "status": {
                "type": "string",
                "description": "Current status of this report file.\n\nEach report file represents a specific time range within the\noverall usage report. File statuses are independent from\neach other and may differ within the same report.\n\nPossible values:\n- queued: File generation is pending\n- in progress: File is currently being generated\n- completed: File has been generated successfully and is available for download\n- failed: File generation failed\n",
                "enum": [
                  "queued",
                  "in progress",
                  "completed",
                  "failed"
                ],
                "example": "completed"
              },
              "fileId": {
                "type": "string",
                "description": "Unique file ID (UUID without hyphens). Use this ID with the Download Usage Report File API to download this individual generated file.",
                "example": "0f49a30b66f9415382ce2251f2ee194d",
                "pattern": "^[0-9a-f]{32}$"
              },
              "fileName": {
                "type": "string",
                "description": "Name of the generated CSV file. Format: resourceType_reportId_orgId_startDate_endDate.csv",
                "example": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2025-01-01_2025-01-31.csv"
              },
              "fileSize": {
                "type": "integer",
                "format": "int64",
                "description": "Size of the generated file in bytes. Available only when the file status is completed.",
                "example": 102400
              },
              "checksum": {
                "type": "string",
                "description": "MD5 checksum of the generated file for integrity verification. Available only when the file status is completed.",
                "example": "a1b2c3d4e5f67890"
              },
              "downloadUrl": {
                "type": "string",
                "description": "Customer-facing API Gateway download URL for this individual file. Available only when the file status is completed. The URL contains the fileId, not the reportId, and still requires authorization.",
                "example": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/0f49a30b66f9415382ce2251f2ee194d/download"
              }
            },
            "$$ref": "#/components/schemas/CCUsageReportFile"
          }
        }
      },
      "example": {
        "reportId": "550e8400e29b41d4a716446655440000",
        "resourceType": "ContactSessionRecord",
        "orgId": "1eb65fdf-9643-417f-9974-ad72cae0e10f",
        "status": "completed",
        "createdTime": "2026-01-22T09:31:04Z",
        "completedTime": "2026-01-22T10:15:30Z",
        "expiryTime": "2026-01-29T10:15:30Z",
        "reportFiles": [
          {
            "startDate": "2025-12-23",
            "endDate": "2025-12-31",
            "status": "completed",
            "fileId": "0f49a30b66f9415382ce2251f2ee194d",
            "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2025-12-23_2025-12-31.csv",
            "fileSize": 102400,
            "checksum": "a1b2c3d4e5f67890",
            "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/0f49a30b66f9415382ce2251f2ee194d/download"
          },
          {
            "startDate": "2026-01-01",
            "endDate": "2026-01-22",
            "status": "completed",
            "fileId": "782ae11e495b4b6d9c6a9d9a2469e7c4",
            "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2026-01-01_2026-01-22.csv",
            "fileSize": 204800,
            "checksum": "b1c2d3e4f5a67890",
            "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/782ae11e495b4b6d9c6a9d9a2469e7c4/download"
          }
        ]
      },
      "$$ref": "#/components/schemas/CCUsageReport"
    },
    "example": [
      {
        "reportId": "550e8400e29b41d4a716446655440000",
        "resourceType": "ContactSessionRecord",
        "orgId": "1eb65fdf-9643-417f-9974-ad72cae0e10f",
        "status": "completed",
        "createdTime": "2026-01-22T09:31:04Z",
        "completedTime": "2026-01-22T10:15:30Z",
        "expiryTime": "2026-01-29T10:15:30Z",
        "reportFiles": [
          {
            "startDate": "2025-12-23",
            "endDate": "2025-12-31",
            "status": "completed",
            "fileId": "0f49a30b66f9415382ce2251f2ee194d",
            "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2025-12-23_2025-12-31.csv",
            "fileSize": 102400,
            "checksum": "a1b2c3d4e5f67890",
            "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/0f49a30b66f9415382ce2251f2ee194d/download"
          },
          {
            "startDate": "2026-01-01",
            "endDate": "2026-01-22",
            "status": "completed",
            "fileId": "782ae11e495b4b6d9c6a9d9a2469e7c4",
            "fileName": "ContactSessionRecord_550e8400e29b41d4a716446655440000_1eb65fdf-9643-417f-9974-ad72cae0e10f_2026-01-01_2026-01-22.csv",
            "fileSize": 204800,
            "checksum": "b1c2d3e4f5a67890",
            "downloadUrl": "https://api.intgus1.ciscoccservice.com/v1/usage-reports/782ae11e495b4b6d9c6a9d9a2469e7c4/download"
          }
        ]
      }
    ]
  }
  ```
- **`400`** — Bad Request: The request was invalid or cannot be otherwise served. An accompanying error message will explain further
- **`401`** — Unauthorized: Authentication credentials were missing or incorrect.
- **`403`** — Forbidden: The request is understood, but it has been refused or access is not allowed.
- **`500`** — Internal Server Error: Something went wrong on the server
- **`502`** — Bad Gateway: The server received an invalid response from an upstream server while processing the request. Try again later.
- **`503`** — Service Unavailable: Server is overloaded with requests. Try again later.
- **`504`** — Gateway Timeout: An upstream server failed to respond on time. If your query uses max parameter, please try to reduce it.

---
