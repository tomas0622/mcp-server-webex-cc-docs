# Webex Contact Center: Journey Documentation & Schema Reference

This document is an automated structured reference of all API endpoints under **Webex Contact Center: Journey**, including OpenAPI specifications, HTTP methods, paths, parameters, request body schemas, and response schemas.

## Table of Contents

- [1. Journey: Customer Identification](#1-journey--customer-identification)
- [2. Journey: Data Ingestion](#2-journey--data-ingestion)
- [3. Journey: Profile Creation and Insights](#3-journey--profile-creation-and-insights)
- [4. Journey: Subscription](#4-journey--subscription)
- [5. Journey: Trigger Actions](#5-journey--trigger-actions)
- [6. Journey: Workspace Management](#6-journey--workspace-management)

---

## 1. Journey: Customer Identification

### 1.1 Customer Identification: Add one/more Identities to a person

**Endpoint:** `PATCH /admin/v1/api/person/add-identities/workspace-id/{workspaceId}/person-id/{personId}`

This Patch Api can be used to add identities(email, phone, customerId) to a person.

Role and Scope: Requires id full admin or any role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `personId` | `path` | `string` | Yes | Person ID |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "phone": {
      "type": "array",
      "description": "Phone Number",
      "example": [
        "+12342342345"
      ],
      "items": {
        "type": "string"
      }
    },
    "email": {
      "type": "array",
      "description": "Email",
      "example": [
        "johndoe@gmail.com"
      ],
      "items": {
        "type": "string"
      }
    },
    "temporaryId": {
      "type": "array",
      "description": "Temporary Id",
      "example": [
        "2342s-sdsd-342345"
      ],
      "items": {
        "type": "string"
      }
    },
    "customerId": {
      "type": "array",
      "description": "Customer Id",
      "example": [
        "234"
      ],
      "items": {
        "type": "string"
      }
    }
  },
  "description": "Add Identities to Person",
  "$$ref": "#/components/schemas/AddIdentitiesToPersonRequestModel"
}
```

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "firstName": {
            "type": "string",
            "description": "firstName",
            "example": "John"
          },
          "lastName": {
            "type": "string",
            "description": "lastName",
            "example": "Doe"
          },
          "phone": {
            "type": "array",
            "description": "Phone Number",
            "example": [
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "email": {
            "type": "array",
            "description": "Email",
            "example": [
              "johndoe@gmail.com"
            ],
            "items": {
              "type": "string"
            }
          },
          "temporaryId": {
            "type": "array",
            "description": "Temporary Id",
            "example": [
              "2342s-sdsd-342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "customerId": {
            "type": "array",
            "description": "Customer Id",
            "example": [
              "234"
            ],
            "items": {
              "type": "string"
            }
          },
          "socialId": {
            "type": "array",
            "description": "Social Id",
            "example": [
              "johndoe@gmail.com,+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "aliases": {
            "type": "array",
            "description": "Aliases",
            "example": [
              "234",
              "johndoe@gmail.com",
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Person Response Model",
        "$$ref": "#/components/schemas/PersonResponseModel"
      }
    },
    "$$ref": "#/components/schemas/PersonResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`401`** — UnAuthorized
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "401 UNAUTHORIZED",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "UnAuthorized"
      },
      "errors": {
        "type": "array",
        "description": "UnAuthorized",
        "example": [
          "UnAuthorized to create resource"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError401"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 1.2 Customer Identification: Add/Remove/Replace details of a Person

**Endpoint:** `PATCH /admin/v1/api/person/workspace-id/{workspaceId}/person-id/{personId}`

The Patch Api can be used to add/remove identities (email, phone, customerId, temporaryId, and socialId) or replace firstName and lastName of an Individual. We support only add, replace, and remove operations. 

For more information on Patch Requests, see this [JSON PATCH guide](https://jsonpatch.com). 

Role and Scope: Requires id full admin role with cjp:config_write or any role with cjp:user or cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `personId` | `path` | `string` | Yes | Person ID |

#### Request Body Schema

```json
{
  "type": "array",
  "items": {
    "required": [
      "op",
      "path"
    ],
    "type": "object",
    "properties": {
      "op": {
        "type": "string",
        "description": "The operation to be performed",
        "example": "replace",
        "enum": [
          "add",
          "remove",
          "replace"
        ]
      },
      "path": {
        "type": "string",
        "description": "A JSON-Pointer. Allowed paths depend on the operation: `add` supports `/phone/-`, `/email/-`, `/customerId/-`, `/temporaryId/-`, and `/socialId/-`; `remove` supports `/phone/{index}`, `/email/{index}`, `/customerId/{index}`, `/temporaryId/{index}`, and `/socialId/{index}`; `replace` supports `/firstName` and `/lastName`.",
        "example": "/firstName"
      },
      "value": {
        "type": "string",
        "description": "The value to be used within the operations.",
        "example": "test"
      }
    },
    "description": "A JSONPatch document as defined by RFC 6902",
    "$$ref": "#/components/schemas/PatchDocument"
  },
  "$$ref": "#/components/schemas/PatchRequest"
}
```

#### Responses

- **`202`** — Accepted
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "firstName": {
            "type": "string",
            "description": "firstName",
            "example": "John"
          },
          "lastName": {
            "type": "string",
            "description": "lastName",
            "example": "Doe"
          },
          "phone": {
            "type": "array",
            "description": "Phone Number",
            "example": [
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "email": {
            "type": "array",
            "description": "Email",
            "example": [
              "johndoe@gmail.com"
            ],
            "items": {
              "type": "string"
            }
          },
          "temporaryId": {
            "type": "array",
            "description": "Temporary Id",
            "example": [
              "2342s-sdsd-342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "customerId": {
            "type": "array",
            "description": "Customer Id",
            "example": [
              "234"
            ],
            "items": {
              "type": "string"
            }
          },
          "socialId": {
            "type": "array",
            "description": "Social Id",
            "example": [
              "johndoe@gmail.com,+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "aliases": {
            "type": "array",
            "description": "Aliases",
            "example": [
              "234",
              "johndoe@gmail.com",
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Person Response Model",
        "$$ref": "#/components/schemas/PersonResponseModel"
      }
    },
    "$$ref": "#/components/schemas/PersonResponse"
  }
  ```
- **`400`** — Bad Request
- **`404`** — Not found
- **`500`** — Internal error

---

### 1.3 Customer Identification: Create a Person

**Endpoint:** `POST /admin/v1/api/person/workspace-id/{workspaceId}`

This API helps to create a Person in JDS.

Role and Scope: Requires id full admin OR any role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "firstName": {
      "type": "string",
      "description": "firstName",
      "example": "John"
    },
    "lastName": {
      "type": "string",
      "description": "lastName",
      "example": "Doe"
    },
    "phone": {
      "type": "array",
      "description": "Phone Number",
      "example": [
        "+12342342345"
      ],
      "items": {
        "type": "string"
      }
    },
    "email": {
      "type": "array",
      "description": "Email",
      "example": [
        "johndoe@gmail.com"
      ],
      "items": {
        "type": "string"
      }
    },
    "temporaryId": {
      "type": "array",
      "description": "Temporary Id",
      "example": [
        "2342s-sdsd-342345"
      ],
      "items": {
        "type": "string"
      }
    },
    "customerId": {
      "type": "array",
      "description": "Customer Id",
      "example": [
        "234"
      ],
      "items": {
        "type": "string"
      }
    }
  },
  "description": "Create Or Update Person",
  "$$ref": "#/components/schemas/CreateOrUpdatePersonRequestModel"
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
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "firstName": {
            "type": "string",
            "description": "firstName",
            "example": "John"
          },
          "lastName": {
            "type": "string",
            "description": "lastName",
            "example": "Doe"
          },
          "phone": {
            "type": "array",
            "description": "Phone Number",
            "example": [
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "email": {
            "type": "array",
            "description": "Email",
            "example": [
              "johndoe@gmail.com"
            ],
            "items": {
              "type": "string"
            }
          },
          "temporaryId": {
            "type": "array",
            "description": "Temporary Id",
            "example": [
              "2342s-sdsd-342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "customerId": {
            "type": "array",
            "description": "Customer Id",
            "example": [
              "234"
            ],
            "items": {
              "type": "string"
            }
          },
          "socialId": {
            "type": "array",
            "description": "Social Id",
            "example": [
              "johndoe@gmail.com,+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "aliases": {
            "type": "array",
            "description": "Aliases",
            "example": [
              "234",
              "johndoe@gmail.com",
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Person Response Model",
        "$$ref": "#/components/schemas/PersonResponseModel"
      }
    },
    "$$ref": "#/components/schemas/PersonResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 1.4 Customer Identification: Creates or merges aliases to an Individual in JDS

**Endpoint:** `POST /admin/v1/api/person/merge-identities/workspace-id/{workspaceId}`

This API enables you to consolidate multiple customer identifiers into a single, unified profile effortlessly. By integrating it with your Flow Designer, you can automatically retrieve and merge customer identifiers from various systems, such as your CRM or other third-party tools. This integration ensures all relevant data is consolidated into one profile, enhancing personalization and streamlining customer interactions. 

**Adding a New Alias** - To associate an additional alias (e.g., a new phone number) with an existing customer profile, simply update the API with the new identifier while leaving the existing identifiers intact. The system will automatically merge the new alias into the current profile, maintaining a comprehensive view of the customer.

**Removing an Alias** - If you need to delete an alias from a customer’s profile, set the override flag to true in your API request. Include only the identifiers you wish to retain in the payload. The system will remove any identifiers not included in the updated payload, keeping the profile streamlined and up-to-date.

Role and Scope: Requires id full admin OR any role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "override": {
      "type": "boolean",
      "description": "Override flag which will override the existing person with the new data if set to true. Default is false.",
      "example": false
    },
    "firstName": {
      "type": "string",
      "description": "firstName",
      "example": "John"
    },
    "lastName": {
      "type": "string",
      "description": "lastName",
      "example": "Doe"
    },
    "phone": {
      "uniqueItems": true,
      "type": "array",
      "description": "Phone Number",
      "example": [
        "+12342342345"
      ],
      "items": {
        "type": "string"
      }
    },
    "email": {
      "uniqueItems": true,
      "type": "array",
      "description": "Email",
      "example": [
        "johndoe@gmail.com"
      ],
      "items": {
        "type": "string"
      }
    },
    "temporaryId": {
      "uniqueItems": true,
      "type": "array",
      "description": "Temporary Id",
      "example": [
        "2342s-sdsd-342345"
      ],
      "items": {
        "type": "string"
      }
    },
    "customerId": {
      "uniqueItems": true,
      "type": "array",
      "description": "Customer Id",
      "example": [
        "234"
      ],
      "items": {
        "type": "string"
      }
    },
    "socialId": {
      "uniqueItems": true,
      "type": "array",
      "description": "Social Id",
      "example": [
        "johndoe@gmail.com,+12342342345"
      ],
      "items": {
        "type": "string"
      }
    }
  },
  "description": "Merge Person",
  "$$ref": "#/components/schemas/MergePersonRequestModel"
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
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "firstName": {
            "type": "string",
            "description": "firstName",
            "example": "John"
          },
          "lastName": {
            "type": "string",
            "description": "lastName",
            "example": "Doe"
          },
          "phone": {
            "type": "array",
            "description": "Phone Number",
            "example": [
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "email": {
            "type": "array",
            "description": "Email",
            "example": [
              "johndoe@gmail.com"
            ],
            "items": {
              "type": "string"
            }
          },
          "temporaryId": {
            "type": "array",
            "description": "Temporary Id",
            "example": [
              "2342s-sdsd-342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "customerId": {
            "type": "array",
            "description": "Customer Id",
            "example": [
              "234"
            ],
            "items": {
              "type": "string"
            }
          },
          "socialId": {
            "type": "array",
            "description": "Social Id",
            "example": [
              "johndoe@gmail.com,+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "aliases": {
            "type": "array",
            "description": "Aliases",
            "example": [
              "234",
              "johndoe@gmail.com",
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Person Response Model",
        "$$ref": "#/components/schemas/PersonResponseModel"
      }
    },
    "$$ref": "#/components/schemas/PersonResponse"
  }
  ```
- **`400`** — Bad Request
- **`404`** — Not found
- **`500`** — Internal error

---

### 1.5 Customer Identification: Delete specific Person by id

**Endpoint:** `DELETE /admin/v1/api/person/workspace-id/{workspaceId}/person-id/{personId}`

Delete Person Details searched by Person id in JDS. 

Role and Scope: Requires id full admin or any role with cjp:config_write scope

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `personId` | `path` | `string` | Yes | Person ID |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "firstName": {
            "type": "string",
            "description": "firstName",
            "example": "John"
          },
          "lastName": {
            "type": "string",
            "description": "lastName",
            "example": "Doe"
          },
          "phone": {
            "type": "array",
            "description": "Phone Number",
            "example": [
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "email": {
            "type": "array",
            "description": "Email",
            "example": [
              "johndoe@gmail.com"
            ],
            "items": {
              "type": "string"
            }
          },
          "temporaryId": {
            "type": "array",
            "description": "Temporary Id",
            "example": [
              "2342s-sdsd-342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "customerId": {
            "type": "array",
            "description": "Customer Id",
            "example": [
              "234"
            ],
            "items": {
              "type": "string"
            }
          },
          "socialId": {
            "type": "array",
            "description": "Social Id",
            "example": [
              "johndoe@gmail.com,+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "aliases": {
            "type": "array",
            "description": "Aliases",
            "example": [
              "234",
              "johndoe@gmail.com",
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Person Response Model",
        "$$ref": "#/components/schemas/PersonResponseModel"
      }
    },
    "$$ref": "#/components/schemas/PersonResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 1.6 Customer Identification: Get all or a specific Person Details

**Endpoint:** `GET /admin/v1/api/person/workspace-id/{workspaceId}`

Get Person Details in JDS. If personId is provided by query parameter, this returns the Person whose personId matches the parameter.
If not, this will return ALL the Persons within the organization and workspace. 

Role and Scope: Requires id full admin role with cjp:config_write or cjp:config_read scope. Or it requires any role with cjp:user, cjp:config_write  or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `personId` | `query` | `string` | No | Person ID |
| `filter` | `query` | `string` | No | Optional filter which can be applied to the elements to be fetched.   This parameter uses the RSQL query syntax, a URI-friendly format for expressing criteria for filtering REST entities. For more information about RSQL in general, see [this reference](https://developer.here.com/documentation/data-client-library/dev_guide/client/rsql.html). For a list of supported operators, see this [syntax guide](https://github.com/perplexhub/rsql-jpa-specification#rsql-syntax-reference). |
| `sortBy` | `query` | `string` | No | Sort By Field |
| `sort` | `query` | `string` | No | Sort direction |
| `page` | `query` | `integer` | No | Index of the page of results to be fetched.  Results are returned in blocks of pageSize elements. This parameter specifies which page number to retrieve. The page numbering starts with 0. |
| `pageSize` | `query` | `integer` | No | Number of items to be displayed on a page |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "array",
        "description": "Data part of the response",
        "items": {
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "description": "Profile View Template Id",
              "example": "638505f32332c8200dac025e"
            },
            "firstName": {
              "type": "string",
              "description": "firstName",
              "example": "John"
            },
            "lastName": {
              "type": "string",
              "description": "lastName",
              "example": "Doe"
            },
            "phone": {
              "type": "array",
              "description": "Phone Number",
              "example": [
                "+12342342345"
              ],
              "items": {
                "type": "string"
              }
            },
            "email": {
              "type": "array",
              "description": "Email",
              "example": [
                "johndoe@gmail.com"
              ],
              "items": {
                "type": "string"
              }
            },
            "temporaryId": {
              "type": "array",
              "description": "Temporary Id",
              "example": [
                "2342s-sdsd-342345"
              ],
              "items": {
                "type": "string"
              }
            },
            "customerId": {
              "type": "array",
              "description": "Customer Id",
              "example": [
                "234"
              ],
              "items": {
                "type": "string"
              }
            },
            "socialId": {
              "type": "array",
              "description": "Social Id",
              "example": [
                "johndoe@gmail.com,+12342342345"
              ],
              "items": {
                "type": "string"
              }
            },
            "aliases": {
              "type": "array",
              "description": "Aliases",
              "example": [
                "234",
                "johndoe@gmail.com",
                "+12342342345"
              ],
              "items": {
                "type": "string"
              }
            }
          },
          "description": "Person Response Model",
          "$$ref": "#/components/schemas/PersonResponseModel"
        }
      }
    },
    "$$ref": "#/components/schemas/PersonGetResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 1.7 Customer Identification: Merges Identities to a Primary Identity

**Endpoint:** `POST /admin/v1/api/person/merge/workspace-id/{workspaceId}/primary-person-id/{primaryPersonId}`

Merges one/more Identities to a **Primary** Individual in JDS. 

Role and Scope: Requires id full admin role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `primaryPersonId` | `path` | `string` | Yes | Primary Person ID |

#### Request Body Schema

```json
{
  "required": [
    "personIdsToMerge"
  ],
  "type": "object",
  "properties": {
    "personIdsToMerge": {
      "maxItems": 2147483647,
      "minItems": 1,
      "type": "array",
      "description": "List of Person Ids to merge",
      "example": [
        "6435e80153802b2a273bae3a",
        "6435e80153802b2a273bae3b",
        "6435e80153802b2a273bae3c"
      ],
      "items": {
        "type": "string"
      }
    }
  },
  "description": "Merge two or more persons",
  "$$ref": "#/components/schemas/MergePersonsRequest"
}
```

#### Responses

- **`202`** — Accepted
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "firstName": {
            "type": "string",
            "description": "firstName",
            "example": "John"
          },
          "lastName": {
            "type": "string",
            "description": "lastName",
            "example": "Doe"
          },
          "phone": {
            "type": "array",
            "description": "Phone Number",
            "example": [
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "email": {
            "type": "array",
            "description": "Email",
            "example": [
              "johndoe@gmail.com"
            ],
            "items": {
              "type": "string"
            }
          },
          "temporaryId": {
            "type": "array",
            "description": "Temporary Id",
            "example": [
              "2342s-sdsd-342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "customerId": {
            "type": "array",
            "description": "Customer Id",
            "example": [
              "234"
            ],
            "items": {
              "type": "string"
            }
          },
          "socialId": {
            "type": "array",
            "description": "Social Id",
            "example": [
              "johndoe@gmail.com,+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "aliases": {
            "type": "array",
            "description": "Aliases",
            "example": [
              "234",
              "johndoe@gmail.com",
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Person Response Model",
        "$$ref": "#/components/schemas/PersonResponseModel"
      }
    },
    "$$ref": "#/components/schemas/PersonResponse"
  }
  ```
- **`400`** — Bad Request
- **`404`** — Not found
- **`500`** — Internal error

---

### 1.8 Customer Identification: Remove one/more Identities from a person

**Endpoint:** `PATCH /admin/v1/api/person/remove-identities/workspace-id/{workspaceId}/person-id/{personId}`

This Patch Api can be used to remove identities(email, phone, customerId) from a person.

Role and Scope: Requires id full admin or any role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `personId` | `path` | `string` | Yes | Person ID |

#### Request Body Schema

List Of Identities

```json
{
  "type": "array",
  "items": {
    "type": "string"
  }
}
```

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "firstName": {
            "type": "string",
            "description": "firstName",
            "example": "John"
          },
          "lastName": {
            "type": "string",
            "description": "lastName",
            "example": "Doe"
          },
          "phone": {
            "type": "array",
            "description": "Phone Number",
            "example": [
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "email": {
            "type": "array",
            "description": "Email",
            "example": [
              "johndoe@gmail.com"
            ],
            "items": {
              "type": "string"
            }
          },
          "temporaryId": {
            "type": "array",
            "description": "Temporary Id",
            "example": [
              "2342s-sdsd-342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "customerId": {
            "type": "array",
            "description": "Customer Id",
            "example": [
              "234"
            ],
            "items": {
              "type": "string"
            }
          },
          "socialId": {
            "type": "array",
            "description": "Social Id",
            "example": [
              "johndoe@gmail.com,+12342342345"
            ],
            "items": {
              "type": "string"
            }
          },
          "aliases": {
            "type": "array",
            "description": "Aliases",
            "example": [
              "234",
              "johndoe@gmail.com",
              "+12342342345"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Person Response Model",
        "$$ref": "#/components/schemas/PersonResponseModel"
      }
    },
    "$$ref": "#/components/schemas/PersonResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`401`** — UnAuthorized
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "401 UNAUTHORIZED",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "UnAuthorized"
      },
      "errors": {
        "type": "array",
        "description": "UnAuthorized",
        "example": [
          "UnAuthorized to create resource"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError401"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 1.9 Customer Identification: Search for an Identity via aliases

**Endpoint:** `GET /admin/v1/api/person/workspace-id/{workspaceId}/aliases/{aliases}`

Get one or more Person Details searched by aliases in JDS. Multiple aliases should be separated by a comma.

Role and Scope: Requires id full admin role with cjp:config_write or cjp:config_read scope. Or it requires any role with cjp:user, cjp:config_write  or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `aliases` | `path` | `string` | Yes | Aliases to search for. Multiple aliases should be separated by a comma.    In case the alias(es) contain(s) non-uri-encodable characters, eg: '+', '>' etc, you can URL-encode the same and then pass it as parameter. |
| `sortBy` | `query` | `string` | No | Sort By Field |
| `sort` | `query` | `string` | No | Sort direction |
| `page` | `query` | `integer` | No | Index of the page of results to be fetched.  Results are returned in blocks of pageSize elements. This parameter specifies which page number to retrieve.The page numbering starts with 0. |
| `pageSize` | `query` | `integer` | No | Number of items to be displayed on a page. |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "array",
        "description": "Data part of the response",
        "items": {
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "description": "Profile View Template Id",
              "example": "638505f32332c8200dac025e"
            },
            "firstName": {
              "type": "string",
              "description": "firstName",
              "example": "John"
            },
            "lastName": {
              "type": "string",
              "description": "lastName",
              "example": "Doe"
            },
            "phone": {
              "type": "array",
              "description": "Phone Number",
              "example": [
                "+12342342345"
              ],
              "items": {
                "type": "string"
              }
            },
            "email": {
              "type": "array",
              "description": "Email",
              "example": [
                "johndoe@gmail.com"
              ],
              "items": {
                "type": "string"
              }
            },
            "temporaryId": {
              "type": "array",
              "description": "Temporary Id",
              "example": [
                "2342s-sdsd-342345"
              ],
              "items": {
                "type": "string"
              }
            },
            "customerId": {
              "type": "array",
              "description": "Customer Id",
              "example": [
                "234"
              ],
              "items": {
                "type": "string"
              }
            },
            "socialId": {
              "type": "array",
              "description": "Social Id",
              "example": [
                "johndoe@gmail.com,+12342342345"
              ],
              "items": {
                "type": "string"
              }
            },
            "aliases": {
              "type": "array",
              "description": "Aliases",
              "example": [
                "234",
                "johndoe@gmail.com",
                "+12342342345"
              ],
              "items": {
                "type": "string"
              }
            }
          },
          "description": "Person Response Model",
          "$$ref": "#/components/schemas/PersonResponseModel"
        }
      }
    },
    "$$ref": "#/components/schemas/PersonGetResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

## 2. Journey: Data Ingestion

### 2.1 Data Ingestion: Journey Event Posting

**Endpoint:** `POST /publish/v1/api/event`

Journey Event Posting API accepts events that describe what occurred, when, and by whom on every interaction across touch points and applications. Data Ingestion is based on Cloud Events specification for describing event data in a common way. API accepts data in the form of POST with support for Header based authorization. 

Role and Scope: Requires id full admin role with cjds:admin_org_write or any role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `query` | `string` | Yes | Workspace ID |

#### Request Body Schema

```json
{
  "required": [
    "data",
    "datacontenttype",
    "id",
    "identity",
    "identitytype",
    "source",
    "specversion",
    "type"
  ],
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "description": "Event ID",
      "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
    },
    "specversion": {
      "type": "string",
      "description": "Event Spec Version",
      "example": "1.0"
    },
    "type": {
      "type": "string",
      "description": "Event Type",
      "example": "com.cisco.wxcc.event.agent"
    },
    "source": {
      "type": "string",
      "description": "Event Source",
      "example": "/com/cisco/wxcc/123"
    },
    "time": {
      "type": "string",
      "description": "Event Time",
      "example": "2022-08-15T22:29:43.768Z"
    },
    "identity": {
      "type": "string",
      "description": "Identity",
      "example": "sjohndeo@cisco.com"
    },
    "identitytype": {
      "type": "string",
      "description": "Identity Type",
      "example": "email"
    },
    "previousidentity": {
      "type": "string",
      "description": "Previous Identity",
      "example": "sdeo@cisco.com"
    },
    "datacontenttype": {
      "type": "string",
      "description": "Event Data Content Type",
      "example": "application/json"
    },
    "data": {
      "type": "object",
      "properties": {
        "agentId": {
          "type": "string",
          "description": "Agent Id",
          "example": "109332be-7fc4-4d4d-9488-ebdb8e13b9bbe"
        },
        "destination": {
          "type": "string",
          "description": "destination",
          "example": "+12147651210"
        },
        "profileType": {
          "type": "string",
          "description": "profileType",
          "example": "BLENDED"
        },
        "currentState": {
          "type": "string",
          "description": "currentState",
          "example": "idle"
        },
        "idleCodeId": {
          "type": "string",
          "description": "idleCodeId",
          "example": "AXUr0jX9H5Tuplm_IxiC"
        },
        "createdTime": {
          "type": "string",
          "description": "createdTime",
          "example": "1645819554383"
        }
      },
      "description": "Event Data",
      "$$ref": "#/components/schemas/eventData"
    }
  },
  "description": "Journey Cloud Event Model",
  "$$ref": "#/components/schemas/JourneyCloudEventModel"
}
```

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace ID",
            "example": "ad72cae0e10f-417f-9974-417f-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaWithWorkspaceResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "message": {
            "type": "string",
            "description": "message",
            "example": "Accepted for processing"
          }
        },
        "description": "Data part of the response",
        "$$ref": "#/components/schemas/BaseDataMessageResponseEnvelope"
      }
    },
    "$$ref": "#/components/schemas/JourneyEventPostingResponse"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

## 3. Journey: Profile Creation and Insights

### 3.1 Profile Creation and Insights: Create Template

**Endpoint:** `POST /admin/v1/api/profile-view-template/workspace-id/{workspaceId}`

Creates a Profile View Template in JDS. 

 **Role and Scope**: Requires id full admin or any role with cjp:config_write scope.

 **Template with single rule**: 
  ```
  {
    "name": "ClosedCaller",
    "attributes": [
      {
        "version": "0.1",
        "event": "Closed Queue",
        "metaDataType": "string",
        "metaData": "category",
        "limit": 100,
        "displayName": "ClosedCaller",
        "lookBackDurationType": "minutes",
        "lookBackPeriod": 5,
        "aggregationMode": "Count",
        "rules": {
          "logic": "SINGLE",
          "condition": "Closed Queue,category,string,Value EQ Closed"
        },
        "widgetAttributes": {
          "type": "table"
        },
        "verbose": false
      }
    ]
  }
 ```


 **Example Event:** 
  ```
  {
    "id": "{{$guid}}",
    "specversion": "1.0",
    "type": "Closed Queue",
    "source": "Voice%20Contact",
    "identity": "jes@gmail.com",
    "identitytype": "email",
    "datacontenttype": "application/json",
    "data": {
      "Email": "jes@gmail.com",
      "CallsQueuedNow": "Use GetQueueInfoNode Values",
      "OldestCallTime": "Use GetQueueInfoNode Values",
      "LoggedOnAgents": "Use GetQueueInfoNode Values",
      "PIQ": "Use GetQueueInfoNode Values",
      "EWT": "Use GetQueueInfoNode Values",
      "category": "Closed",
      "origin": "Past Due - 1st Notification",
      "channelType": "QueueCall",
      "channelBreakout": "voice"
    }
  }
  ```


 **Key components of the rule:** 
   * template.event: This refers to the specific event type you want to match (e.g., "Closed Queue").
   * event.type: This refers to the actual event type present in the event data.
   * event.data: This is the dictionary/object containing all the metadata associated with the event.
   * template.rules.condition - category: This is the specific metadata field you want to compare within event.data.
   * template.rules.condition - string: This indicates that the category metadata is a string type.
   * template.rules.condition - Value EQ Closed: This defines the condition: the value of the category field (as a string) must be equal to "Closed".


 **Evaluation process:** 
  1. The rule checks if template.event matches the event.type in the incoming event.
  2. If they match, the rule retrieves the value of the category field from event.data.
  3. It then compares the value of category (treated as a string) to "Closed" using an equality operator (EQ).
  4. If the values are equal, the condition evaluates to True and creates a progressive profile for the identity. Otherwise, it evaluates to False.
  
  The template has lookBackPeriod and lookBackDurationType which decide how long to look back for the calculation. In the above template, it fetches events triggered in the last 5 minutes and performs the aggregation mode on the data received from rules.
  
  * When the aggregation mode is Value, the profile result will have the value of the rule as the output.
  * When the aggregation mode is Count, the profile will have the count of events with category closed in the past 5 minutes.
  * When the aggregation mode is Distinct, the profile will have the value closed.
  * When aggregation mode is Sum, the data type should be Integer or double and it will be the sum of all matching values in the last 5 minutes.
  * When aggregation mode is Max, the data type should be Integer or double and it will be the max of all matching values in the last 5 minutes.
  * When aggregation mode is Min, the data type should be Integer or double and it will be the min of all matching values in the last 5 minutes.
  * When aggregation mode is Average, the data type should be Integer or double and it will be the average of all matching values in the last 5 minutes.


 **Example template with multiple rules :** 
  ```
1. {
2.   "name": "sample-template-multi-condition",
3.   "attributes": [
4.     {
5.       "version": "0.1",
6.       "event": "Quote",
7.       "metaDataType": "string",
8.       "metaData": "email",
9.       "limit": 1,
10.      "displayName": "Email",
11.      "lookBackDurationType": "days",
12.      "lookBackPeriod": 50,
13.      "aggregationMode": "Value",
14.      "rules": {
15.        "args": [
16.          "Quote,isEV,string,Value EQ Yes",
17.          "Quote,isEV,string,Value EQ No",
18.          {
19.            "args": [
20.              "Quote,make,string,Value EQ Honda",
21.              "Quote,model,string,Value EQ CR-V"
22.            ],
23.            "logic": "AND"
24.          }
25.        ],
26.        "logic": "OR"
27.      },
28.      "widgetAttributes": {
29.        "type": "table"
30.      },
31.      "verbose": false
32.    }
33.  ]
34. }
  ```
1. In the above template we have multiple rules.
2. The arguments in line 20 and 21 are evaluated with logical AND condition.
3. Then arguments in line 16 and 17 along with the result for 20 AND 21 are evaluated with logical OR (line 26).

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Request Body Schema

```json
{
  "required": [
    "attributes",
    "name"
  ],
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "description": "Template Name",
      "example": "sample-template"
    },
    "attributes": {
      "type": "array",
      "items": {
        "required": [
          "aggregationMode",
          "displayName",
          "event",
          "limit",
          "lookBackDurationType",
          "lookBackPeriod",
          "metaData",
          "metaDataType",
          "verbose",
          "version"
        ],
        "type": "object",
        "properties": {
          "displayName": {
            "type": "string",
            "description": "displayName",
            "example": "Name"
          },
          "version": {
            "type": "string",
            "description": "version",
            "example": "1.1"
          },
          "event": {
            "type": "string",
            "description": "event",
            "example": "task:new"
          },
          "metaDataType": {
            "type": "string",
            "description": "metaDataType",
            "example": "string"
          },
          "metaData": {
            "type": "string",
            "description": "metaData",
            "example": "origin"
          },
          "limit": {
            "minimum": 0,
            "type": "integer",
            "description": "limit",
            "format": "int32",
            "example": 30
          },
          "lookBackDurationType": {
            "type": "string",
            "description": "lookBackDurationType",
            "example": "days"
          },
          "lookBackPeriod": {
            "minimum": 1,
            "type": "integer",
            "description": "lookBackPeriod",
            "format": "int32",
            "example": 10
          },
          "aggregationMode": {
            "type": "string",
            "description": "aggregationMode",
            "example": "Count"
          },
          "verbose": {
            "type": "boolean",
            "description": "verbose",
            "example": true
          },
          "widgetAttributes": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "description": "type",
                "example": "table"
              }
            },
            "description": "Create or Update WidgetAttributes",
            "example": {
              "type": "table"
            },
            "$$ref": "#/components/schemas/WidgetAttributesRequestModel"
          },
          "rules": {
            "type": "object",
            "description": "Configuration details of the Rules",
            "properties": {
              "logic": {
                "type": "string",
                "description": "logic",
                "example": "OR"
              },
              "args": {
                "type": "array",
                "description": "Arguments",
                "example": [
                  "item buy,price,integer,Sum GT 100",
                  "item buy,sku,integer,Count GT 5"
                ],
                "items": {
                  "type": "string"
                }
              }
            },
            "$$ref": "#/components/schemas/Rules"
          }
        },
        "description": "Create or Update Attribute of a ProfileViewTemplate",
        "$$ref": "#/components/schemas/ProfileViewAttributeRequestModel"
      }
    }
  },
  "description": "Create Or Update Template",
  "$$ref": "#/components/schemas/CreateOrUpdateTemplateModel"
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
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response ",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "name": {
            "type": "string",
            "description": "Template Name",
            "example": "sample-template"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace Id",
            "example": "Customer-Journey-Widget"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization Id",
            "example": "Demo Assure"
          },
          "attributes": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "displayName": {
                  "type": "string",
                  "description": "displayName",
                  "example": "Name"
                },
                "version": {
                  "type": "string",
                  "description": "version",
                  "example": "1.1"
                },
                "event": {
                  "type": "string",
                  "description": "event",
                  "example": "task:new"
                },
                "metaDataType": {
                  "type": "string",
                  "description": "metaDataType",
                  "example": "string"
                },
                "metaData": {
                  "type": "string",
                  "description": "metaData",
                  "example": "origin"
                },
                "limit": {
                  "type": "integer",
                  "description": "limit",
                  "format": "int32",
                  "example": 30
                },
                "lookBackDurationType": {
                  "type": "string",
                  "description": "lookBackDurationType",
                  "example": "days"
                },
                "lookBackPeriod": {
                  "type": "integer",
                  "description": "lookBackPeriod",
                  "format": "int32",
                  "example": 10
                },
                "aggregationMode": {
                  "type": "string",
                  "description": "aggregationMode",
                  "example": "Count"
                },
                "verbose": {
                  "type": "boolean",
                  "description": "verbose",
                  "example": true
                },
                "widgetAttributes": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "table"
                    }
                  },
                  "description": " WidgetAttributes",
                  "example": {
                    "type": "table"
                  },
                  "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                },
                "rules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    },
                    "childrenRules": {
                      "type": "object",
                      "properties": {
                        "type": {
                          "type": "string",
                          "description": "type",
                          "example": "nested"
                        }
                      },
                      "description": "childrenRules",
                      "discriminator": {
                        "propertyName": "type"
                      }
                    }
                  },
                  "description": "Configuration details of the Rules based on which the Action will be triggered",
                  "example": {
                    "logic": "OR",
                    "args": [
                      "item buy,price,integer,Sum GT 100",
                      "item buy,sku,integer,Count GT 5"
                    ]
                  },
                  "discriminator": {
                    "propertyName": "type"
                  },
                  "$$ref": "#/components/schemas/RulesDocument"
                }
              },
              "description": "Attributes under an ProfileViewTemplate",
              "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
            }
          }
        },
        "description": "Template Response Model",
        "$$ref": "#/components/schemas/TemplateResponseModel"
      }
    },
    "$$ref": "#/components/schemas/ProfileResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 3.2 Profile Creation and Insights: Delete Template by template Id

**Endpoint:** `DELETE /admin/v1/api/profile-view-template/workspace-id/{workspaceId}/template-id/{templateId}`

Delete Template By template id in JDS. 

Role and Scope: Requires id full admin or any role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "createdAt": {
        "type": "string",
        "description": "Created Timestamp",
        "example": "2022-10-18T04:21:34.124Z"
      },
      "createdBy": {
        "type": "string",
        "description": "Created By",
        "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "updatedAt": {
        "type": "string",
        "description": "Updated Timestamp",
        "example": "2022-10-18T04:21:34.124Z"
      },
      "updatedBy": {
        "type": "string",
        "description": "Updated By",
        "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "id": {
        "type": "string",
        "description": "Profile View Template Id",
        "example": "638505f32332c8200dac025e"
      },
      "name": {
        "type": "string",
        "description": "Template Name",
        "example": "sample-template"
      },
      "workspaceId": {
        "type": "string",
        "description": "Workspace Id",
        "example": "Customer-Journey-Widget"
      },
      "organizationId": {
        "type": "string",
        "description": "Organization Id",
        "example": "Demo Assure"
      },
      "attributes": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "displayName": {
              "type": "string",
              "description": "displayName",
              "example": "Name"
            },
            "version": {
              "type": "string",
              "description": "version",
              "example": "1.1"
            },
            "event": {
              "type": "string",
              "description": "event",
              "example": "task:new"
            },
            "metaDataType": {
              "type": "string",
              "description": "metaDataType",
              "example": "string"
            },
            "metaData": {
              "type": "string",
              "description": "metaData",
              "example": "origin"
            },
            "limit": {
              "type": "integer",
              "description": "limit",
              "format": "int32",
              "example": 30
            },
            "lookBackDurationType": {
              "type": "string",
              "description": "lookBackDurationType",
              "example": "days"
            },
            "lookBackPeriod": {
              "type": "integer",
              "description": "lookBackPeriod",
              "format": "int32",
              "example": 10
            },
            "aggregationMode": {
              "type": "string",
              "description": "aggregationMode",
              "example": "Count"
            },
            "verbose": {
              "type": "boolean",
              "description": "verbose",
              "example": true
            },
            "widgetAttributes": {
              "type": "object",
              "properties": {
                "type": {
                  "type": "string",
                  "description": "type",
                  "example": "table"
                }
              },
              "description": " WidgetAttributes",
              "example": {
                "type": "table"
              },
              "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
            },
            "rules": {
              "type": "object",
              "properties": {
                "type": {
                  "type": "string",
                  "description": "type",
                  "example": "nested"
                },
                "childrenRules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    }
                  },
                  "description": "childrenRules",
                  "discriminator": {
                    "propertyName": "type"
                  }
                }
              },
              "description": "Configuration details of the Rules based on which the Action will be triggered",
              "example": {
                "logic": "OR",
                "args": [
                  "item buy,price,integer,Sum GT 100",
                  "item buy,sku,integer,Count GT 5"
                ]
              },
              "discriminator": {
                "propertyName": "type"
              },
              "$$ref": "#/components/schemas/RulesDocument"
            }
          },
          "description": "Attributes under an ProfileViewTemplate",
          "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
        }
      }
    },
    "description": "Template Response Model",
    "$$ref": "#/components/schemas/TemplateResponseModel"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 3.3 Profile Creation and Insights: Get A specific Template searched by template id

**Endpoint:** `GET /admin/v1/api/profile-view-template/workspace-id/{workspaceId}/template-id/{templateId}`

Get Template details by template Id in JDS. 

Role and Scope: Requires id full admin role with cjp:config_write or cjp:config_read scope. Or requires any role with cjp:user, cjp:config_write or cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response ",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "name": {
            "type": "string",
            "description": "Template Name",
            "example": "sample-template"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace Id",
            "example": "Customer-Journey-Widget"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization Id",
            "example": "Demo Assure"
          },
          "attributes": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "displayName": {
                  "type": "string",
                  "description": "displayName",
                  "example": "Name"
                },
                "version": {
                  "type": "string",
                  "description": "version",
                  "example": "1.1"
                },
                "event": {
                  "type": "string",
                  "description": "event",
                  "example": "task:new"
                },
                "metaDataType": {
                  "type": "string",
                  "description": "metaDataType",
                  "example": "string"
                },
                "metaData": {
                  "type": "string",
                  "description": "metaData",
                  "example": "origin"
                },
                "limit": {
                  "type": "integer",
                  "description": "limit",
                  "format": "int32",
                  "example": 30
                },
                "lookBackDurationType": {
                  "type": "string",
                  "description": "lookBackDurationType",
                  "example": "days"
                },
                "lookBackPeriod": {
                  "type": "integer",
                  "description": "lookBackPeriod",
                  "format": "int32",
                  "example": 10
                },
                "aggregationMode": {
                  "type": "string",
                  "description": "aggregationMode",
                  "example": "Count"
                },
                "verbose": {
                  "type": "boolean",
                  "description": "verbose",
                  "example": true
                },
                "widgetAttributes": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "table"
                    }
                  },
                  "description": " WidgetAttributes",
                  "example": {
                    "type": "table"
                  },
                  "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                },
                "rules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    },
                    "childrenRules": {
                      "type": "object",
                      "properties": {
                        "type": {
                          "type": "string",
                          "description": "type",
                          "example": "nested"
                        }
                      },
                      "description": "childrenRules",
                      "discriminator": {
                        "propertyName": "type"
                      }
                    }
                  },
                  "description": "Configuration details of the Rules based on which the Action will be triggered",
                  "example": {
                    "logic": "OR",
                    "args": [
                      "item buy,price,integer,Sum GT 100",
                      "item buy,sku,integer,Count GT 5"
                    ]
                  },
                  "discriminator": {
                    "propertyName": "type"
                  },
                  "$$ref": "#/components/schemas/RulesDocument"
                }
              },
              "description": "Attributes under an ProfileViewTemplate",
              "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
            }
          }
        },
        "description": "Template Response Model",
        "$$ref": "#/components/schemas/TemplateResponseModel"
      }
    },
    "$$ref": "#/components/schemas/ProfileResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 3.4 Profile Creation and Insights: Get A specific Template searched by template name

**Endpoint:** `GET /admin/v1/api/profile-view-template/workspace-id/{workspaceId}/template-name/{templateName}`

Get Template details by template Name in JDS. 

Role and Scope: Requires id full admin role with cjp:config_write or cjp:config_read scope. Or requires any role with cjp:user, cjp:config_write or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateName` | `path` | `string` | Yes | Template Name |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response ",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "name": {
            "type": "string",
            "description": "Template Name",
            "example": "sample-template"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace Id",
            "example": "Customer-Journey-Widget"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization Id",
            "example": "Demo Assure"
          },
          "attributes": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "displayName": {
                  "type": "string",
                  "description": "displayName",
                  "example": "Name"
                },
                "version": {
                  "type": "string",
                  "description": "version",
                  "example": "1.1"
                },
                "event": {
                  "type": "string",
                  "description": "event",
                  "example": "task:new"
                },
                "metaDataType": {
                  "type": "string",
                  "description": "metaDataType",
                  "example": "string"
                },
                "metaData": {
                  "type": "string",
                  "description": "metaData",
                  "example": "origin"
                },
                "limit": {
                  "type": "integer",
                  "description": "limit",
                  "format": "int32",
                  "example": 30
                },
                "lookBackDurationType": {
                  "type": "string",
                  "description": "lookBackDurationType",
                  "example": "days"
                },
                "lookBackPeriod": {
                  "type": "integer",
                  "description": "lookBackPeriod",
                  "format": "int32",
                  "example": 10
                },
                "aggregationMode": {
                  "type": "string",
                  "description": "aggregationMode",
                  "example": "Count"
                },
                "verbose": {
                  "type": "boolean",
                  "description": "verbose",
                  "example": true
                },
                "widgetAttributes": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "table"
                    }
                  },
                  "description": " WidgetAttributes",
                  "example": {
                    "type": "table"
                  },
                  "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                },
                "rules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    },
                    "childrenRules": {
                      "type": "object",
                      "properties": {
                        "type": {
                          "type": "string",
                          "description": "type",
                          "example": "nested"
                        }
                      },
                      "description": "childrenRules",
                      "discriminator": {
                        "propertyName": "type"
                      }
                    }
                  },
                  "description": "Configuration details of the Rules based on which the Action will be triggered",
                  "example": {
                    "logic": "OR",
                    "args": [
                      "item buy,price,integer,Sum GT 100",
                      "item buy,sku,integer,Count GT 5"
                    ]
                  },
                  "discriminator": {
                    "propertyName": "type"
                  },
                  "$$ref": "#/components/schemas/RulesDocument"
                }
              },
              "description": "Attributes under an ProfileViewTemplate",
              "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
            }
          }
        },
        "description": "Template Response Model",
        "$$ref": "#/components/schemas/TemplateResponseModel"
      }
    },
    "$$ref": "#/components/schemas/ProfileResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 3.5 Profile Creation and Insights: Get All Template Details

**Endpoint:** `GET /admin/v1/api/profile-view-template/workspace-id/{workspaceId}`

Get Template details by Organization Id and workspaceId in JDS. 

Role and Scope: Requires id full admin role with cjp:config_write or cjp:config_read scope. Or requires any role with cjp:user, cjp:config_write or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `filter` | `query` | `string` | No | Optional filter which can be applied to the elements to be fetched.   This parameter uses the RSQL query syntax, a URI-friendly format for expressing criteria for filtering REST entities. For more information about RSQL in general, see [this reference](https://developer.here.com/documentation/data-client-library/dev_guide/client/rsql.html). For a list of supported operators, see this [syntax guide](https://github.com/perplexhub/rsql-jpa-specification#rsql-syntax-reference). |
| `sort` | `query` | `string` | No | Sort direction |
| `sortBy` | `query` | `string` | No | Sort By Field |
| `page` | `query` | `integer` | No | Index of the page of results to be fetched.  Results are returned in blocks of pageSize elements. This parameter specifies which page number to retrieve.The page numbering starts with 0. |
| `pageSize` | `query` | `integer` | No | Number of items to be displayed on a page. |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response ",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "array",
        "description": "Data part of the response",
        "items": {
          "type": "object",
          "properties": {
            "createdAt": {
              "type": "string",
              "description": "Created Timestamp",
              "example": "2022-10-18T04:21:34.124Z"
            },
            "createdBy": {
              "type": "string",
              "description": "Created By",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "updatedAt": {
              "type": "string",
              "description": "Updated Timestamp",
              "example": "2022-10-18T04:21:34.124Z"
            },
            "updatedBy": {
              "type": "string",
              "description": "Updated By",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "id": {
              "type": "string",
              "description": "Profile View Template Id",
              "example": "638505f32332c8200dac025e"
            },
            "name": {
              "type": "string",
              "description": "Template Name",
              "example": "sample-template"
            },
            "workspaceId": {
              "type": "string",
              "description": "Workspace Id",
              "example": "Customer-Journey-Widget"
            },
            "organizationId": {
              "type": "string",
              "description": "Organization Id",
              "example": "Demo Assure"
            },
            "attributes": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "displayName": {
                    "type": "string",
                    "description": "displayName",
                    "example": "Name"
                  },
                  "version": {
                    "type": "string",
                    "description": "version",
                    "example": "1.1"
                  },
                  "event": {
                    "type": "string",
                    "description": "event",
                    "example": "task:new"
                  },
                  "metaDataType": {
                    "type": "string",
                    "description": "metaDataType",
                    "example": "string"
                  },
                  "metaData": {
                    "type": "string",
                    "description": "metaData",
                    "example": "origin"
                  },
                  "limit": {
                    "type": "integer",
                    "description": "limit",
                    "format": "int32",
                    "example": 30
                  },
                  "lookBackDurationType": {
                    "type": "string",
                    "description": "lookBackDurationType",
                    "example": "days"
                  },
                  "lookBackPeriod": {
                    "type": "integer",
                    "description": "lookBackPeriod",
                    "format": "int32",
                    "example": 10
                  },
                  "aggregationMode": {
                    "type": "string",
                    "description": "aggregationMode",
                    "example": "Count"
                  },
                  "verbose": {
                    "type": "boolean",
                    "description": "verbose",
                    "example": true
                  },
                  "widgetAttributes": {
                    "type": "object",
                    "properties": {
                      "type": {
                        "type": "string",
                        "description": "type",
                        "example": "table"
                      }
                    },
                    "description": " WidgetAttributes",
                    "example": {
                      "type": "table"
                    },
                    "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                  },
                  "rules": {
                    "type": "object",
                    "properties": {
                      "type": {
                        "type": "string",
                        "description": "type",
                        "example": "nested"
                      },
                      "childrenRules": {
                        "type": "object",
                        "properties": {
                          "type": {
                            "type": "string",
                            "description": "type",
                            "example": "nested"
                          }
                        },
                        "description": "childrenRules",
                        "discriminator": {
                          "propertyName": "type"
                        }
                      }
                    },
                    "description": "Configuration details of the Rules based on which the Action will be triggered",
                    "example": {
                      "logic": "OR",
                      "args": [
                        "item buy,price,integer,Sum GT 100",
                        "item buy,sku,integer,Count GT 5"
                      ]
                    },
                    "discriminator": {
                      "propertyName": "type"
                    },
                    "$$ref": "#/components/schemas/RulesDocument"
                  }
                },
                "description": "Attributes under an ProfileViewTemplate",
                "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
              }
            }
          },
          "description": "Template Response Model",
          "$$ref": "#/components/schemas/TemplateResponseModel"
        }
      }
    },
    "$$ref": "#/components/schemas/ProfileGetResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 3.6 Profile Creation and Insights: Historic Journey Events

**Endpoint:** `GET /v1/api/events/workspace-id/{workspaceId}`

Getting Historic Customer Journey Events from Pinot. These events are append-only, immutable data ledger that can be queried to retrieve snapshot of latest events that moment in time or historically to play-back events as they occurred to understand or analyze Journeys using ML/AI models. 

Role and Scope: Requires id full admin role with cjds:admin_org_write or cjds:admin_org_read scope. Or requires any role with cjp:user, cjp:config_write or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `identity` | `query` | `string` | No | Identity to search events for.    In case the identity contains non-uri-encodable characters, eg: '+', '>' etc, you can URL-encode the same and then pass it as parameter. |
| `sortBy` | `query` | `string` | No | sort By Field |
| `sort` | `query` | `string` | No | sort direction |
| `filter` | `query` | `string` | No | Optional filter which can be applied to the elements to be fetched.  This parameter uses the RSQL query syntax, a URI-friendly format for expressing criteria for filtering REST entities. For more information about RSQL in general, see [this reference](https://developer.here.com/documentation/data-client-library/dev_guide/client/rsql.html). For a list of supported operators, see this  [syntax guide](https://github.com/perplexhub/rsql-jpa-specification#rsql-syntax-reference). |
| `data` | `query` | `string` | No | Optional filter on data filed which can be applied to the elements to be fetched.  This parameter uses the RSQL query syntax, a URI-friendly format for expressing criteria for filtering REST entities. For more information about RSQL in general, see [this reference](https://developer.here.com/documentation/data-client-library/dev_guide/client/rsql.html). For a list of supported operators, see this  [syntax guide](https://github.com/perplexhub/rsql-jpa-specification#rsql-syntax-reference). |
| `page` | `query` | `integer` | No | Index of the page of results to be fetched.  Results are returned in blocks of pageSize elements. This parameter specifies which page number to retrieve.The page numbering starts with 0. |
| `pageSize` | `query` | `integer` | No | Number of items to be displayed on a page. |

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace ID",
            "example": "ad72cae0e10f-417f-9974-417f-ad72cae0e10f"
          },
          "resultCount": {
            "type": "integer",
            "description": "Result Count",
            "format": "int32",
            "example": 10
          },
          "identity": {
            "type": "string",
            "description": "identity",
            "example": "ram@cisco.com"
          }
        },
        "$$ref": "#/components/schemas/JourneyEventStreamMetaDataModel"
      },
      "data": {
        "type": "array",
        "items": {
          "required": [
            "data",
            "datacontenttype",
            "id",
            "identity",
            "identitytype",
            "source",
            "specversion",
            "type"
          ],
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "description": "Event ID",
              "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "specversion": {
              "type": "string",
              "description": "Event Spec Version",
              "example": "1.0"
            },
            "type": {
              "type": "string",
              "description": "Event Type",
              "example": "com.cisco.wxcc.event.agent"
            },
            "source": {
              "type": "string",
              "description": "Event Source",
              "example": "/com/cisco/wxcc/123"
            },
            "time": {
              "type": "string",
              "description": "Event Time",
              "example": "2022-08-15T22:29:43.768Z"
            },
            "identity": {
              "type": "string",
              "description": "Identity",
              "example": "sjohndeo@cisco.com"
            },
            "identitytype": {
              "type": "string",
              "description": "Identity Type",
              "example": "email"
            },
            "previousidentity": {
              "type": "string",
              "description": "Previous Identity",
              "example": "sdeo@cisco.com"
            },
            "datacontenttype": {
              "type": "string",
              "description": "Event Data Content Type",
              "example": "application/json"
            },
            "data": {
              "type": "object",
              "properties": {
                "agentId": {
                  "type": "string",
                  "description": "Agent Id",
                  "example": "109332be-7fc4-4d4d-9488-ebdb8e13b9bbe"
                },
                "destination": {
                  "type": "string",
                  "description": "destination",
                  "example": "+12147651210"
                },
                "profileType": {
                  "type": "string",
                  "description": "profileType",
                  "example": "BLENDED"
                },
                "currentState": {
                  "type": "string",
                  "description": "currentState",
                  "example": "idle"
                },
                "idleCodeId": {
                  "type": "string",
                  "description": "idleCodeId",
                  "example": "AXUr0jX9H5Tuplm_IxiC"
                },
                "createdTime": {
                  "type": "string",
                  "description": "createdTime",
                  "example": "1645819554383"
                }
              },
              "description": "Event Data",
              "$$ref": "#/components/schemas/eventData"
            }
          },
          "description": "Journey Cloud Event Model",
          "$$ref": "#/components/schemas/JourneyCloudEventModel"
        }
      }
    },
    "$$ref": "#/components/schemas/JourneyEventStreamModel"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 3.7 Profile Creation and Insights: Historic Progressive Profile View

**Endpoint:** `GET /v1/api/progressive-profile-view/workspace-id/{workspaceId}/person-id/{personId}/template-id/{templateId}`

Get Historic Progressive Profile View in JDS. 

Role and Scope: Requires id full admin role with cjds:admin_org_write or cjds:admin_org_read scope. Or requires any role with cjp:user, cjp:config_write or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `personId` | `path` | `string` | Yes | Person ID |
| `templateId` | `path` | `string` | Yes | Template ID |

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace ID",
            "example": "ad72cae0e10f-417f-9974-417f-ad72cae0e10f"
          },
          "personId": {
            "type": "string",
            "description": "personId",
            "example": "642f1c56276e305287405167"
          },
          "templateId": {
            "type": "string",
            "description": "templateId",
            "example": "922f1c56276e305287405162"
          }
        },
        "$$ref": "#/components/schemas/ProgressiveProfileViewMetaDataModel"
      },
      "data": {
        "type": "array",
        "items": {
          "required": [
            "organizationId",
            "personId",
            "templateId",
            "workspaceId"
          ],
          "type": "object",
          "properties": {
            "workspaceId": {
              "type": "string",
              "description": "Workspace ID",
              "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "organizationId": {
              "type": "string",
              "description": "Organization ID",
              "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "personId": {
              "type": "string",
              "description": "Person ID",
              "example": "6ab65fdf12833j3iu"
            },
            "templateId": {
              "type": "string",
              "description": "Template ID",
              "example": "9ab65fdfcae0e10f"
            },
            "searchFilter": {
              "type": "string",
              "description": "search Filter",
              "example": "9ab65fdfcae0e10f"
            },
            "attributes": {
              "type": "array",
              "description": "Attributes",
              "items": {
                "type": "object",
                "properties": {
                  "queryTemplate": {
                    "type": "object",
                    "properties": {
                      "displayName": {
                        "type": "string",
                        "description": "displayName",
                        "example": "Name"
                      },
                      "version": {
                        "type": "string",
                        "description": "version",
                        "example": "1.1"
                      },
                      "event": {
                        "type": "string",
                        "description": "event",
                        "example": "task:new"
                      },
                      "metaDataType": {
                        "type": "string",
                        "description": "metaDataType",
                        "example": "string"
                      },
                      "metaData": {
                        "type": "string",
                        "description": "metaData",
                        "example": "origin"
                      },
                      "limit": {
                        "type": "integer",
                        "description": "limit",
                        "format": "int32",
                        "example": 30
                      },
                      "lookBackDurationType": {
                        "type": "string",
                        "description": "lookBackDurationType",
                        "example": "days"
                      },
                      "lookBackPeriod": {
                        "type": "integer",
                        "description": "lookBackPeriod",
                        "format": "int32",
                        "example": 10
                      },
                      "aggregationMode": {
                        "type": "string",
                        "description": "aggregationMode",
                        "example": "Count"
                      },
                      "verbose": {
                        "type": "boolean",
                        "description": "verbose",
                        "example": true
                      },
                      "widgetAttributes": {
                        "type": "object",
                        "properties": {
                          "type": {
                            "type": "string",
                            "description": "type",
                            "example": "table"
                          }
                        },
                        "description": " WidgetAttributes",
                        "example": {
                          "type": "table"
                        },
                        "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                      },
                      "rules": {
                        "type": "object",
                        "properties": {
                          "type": {
                            "type": "string",
                            "description": "type",
                            "example": "nested"
                          },
                          "childrenRules": {
                            "type": "object",
                            "properties": {
                              "type": {
                                "type": "string",
                                "description": "type",
                                "example": "nested"
                              }
                            },
                            "description": "childrenRules",
                            "discriminator": {
                              "propertyName": "type"
                            }
                          }
                        },
                        "description": "Configuration details of the Rules based on which the Action will be triggered",
                        "example": {
                          "logic": "OR",
                          "args": [
                            "item buy,price,integer,Sum GT 100",
                            "item buy,sku,integer,Count GT 5"
                          ]
                        },
                        "discriminator": {
                          "propertyName": "type"
                        },
                        "$$ref": "#/components/schemas/RulesDocument"
                      }
                    },
                    "description": "Attributes under an ProfileViewTemplate",
                    "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
                  },
                  "result": {
                    "type": "string",
                    "description": "Result Object",
                    "example": "\"{\"success\"}\""
                  },
                  "error": {
                    "type": "string",
                    "description": "Error data",
                    "example": "failed"
                  },
                  "journeyEvents": {
                    "type": "array",
                    "description": "Journey Events",
                    "example": [
                      "testEvent"
                    ],
                    "items": {
                      "type": "string"
                    }
                  }
                },
                "$$ref": "#/components/schemas/ProgressiveProfileViewAttributes"
              }
            },
            "systemMetdata": {
              "type": "object",
              "properties": {
                "journeyActionTriggerHistories": {
                  "type": "array",
                  "items": {
                    "required": [
                      "actionId",
                      "doNotDisturbPeriod",
                      "triggeredAt"
                    ],
                    "type": "object",
                    "properties": {
                      "actionId": {
                        "type": "string",
                        "description": "Action Id",
                        "example": "3489032dsfhsdf34"
                      },
                      "triggeredAt": {
                        "type": "string",
                        "description": "Triggered Date",
                        "format": "date-time",
                        "example": "2022-10-18T04:21:34.124Z"
                      },
                      "doNotDisturbPeriod": {
                        "type": "string",
                        "description": "Do Not Disturb Period",
                        "example": "10"
                      }
                    },
                    "$$ref": "#/components/schemas/JourneyActionTriggerHistory"
                  }
                }
              },
              "description": "ProfileViewSystemMetdata",
              "$$ref": "#/components/schemas/ProfileViewSystemMetadata"
            },
            "timestamp": {
              "type": "string",
              "description": "TimeStamp",
              "example": "9ab65fdfcae0e10f"
            }
          },
          "description": "Create Or Update Progressive Profile View",
          "$$ref": "#/components/schemas/ProgressiveProfileViewModel"
        }
      }
    },
    "$$ref": "#/components/schemas/ProgressiveProfileViewStreamModel"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`404`** — Not Found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 3.8 Profile Creation and Insights: Historic Progressive Profile View By Template Id

**Endpoint:** `GET /v1/api/progressive-profile-view/workspace-id/{workspaceId}/identity/{identity}/template-id/{templateId}`

Get Historic Progressive Profile View in JDS. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_read or cjds:admin_org_write scopes or cjp:config_read or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `identity` | `path` | `string` | Yes | identity |
| `templateId` | `path` | `string` | Yes | Template ID |

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace ID",
            "example": "ad72cae0e10f-417f-9974-417f-ad72cae0e10f"
          },
          "personId": {
            "type": "string",
            "description": "personId",
            "example": "642f1c56276e305287405167"
          },
          "templateId": {
            "type": "string",
            "description": "templateId",
            "example": "922f1c56276e305287405162"
          }
        },
        "$$ref": "#/components/schemas/ProgressiveProfileViewMetaDataModel"
      },
      "data": {
        "type": "array",
        "items": {
          "required": [
            "organizationId",
            "personId",
            "templateId",
            "workspaceId"
          ],
          "type": "object",
          "properties": {
            "workspaceId": {
              "type": "string",
              "description": "Workspace ID",
              "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "organizationId": {
              "type": "string",
              "description": "Organization ID",
              "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "personId": {
              "type": "string",
              "description": "Person ID",
              "example": "6ab65fdf12833j3iu"
            },
            "templateId": {
              "type": "string",
              "description": "Template ID",
              "example": "9ab65fdfcae0e10f"
            },
            "searchFilter": {
              "type": "string",
              "description": "search Filter",
              "example": "9ab65fdfcae0e10f"
            },
            "attributes": {
              "type": "array",
              "description": "Attributes",
              "items": {
                "type": "object",
                "properties": {
                  "queryTemplate": {
                    "type": "object",
                    "properties": {
                      "displayName": {
                        "type": "string",
                        "description": "displayName",
                        "example": "Name"
                      },
                      "version": {
                        "type": "string",
                        "description": "version",
                        "example": "1.1"
                      },
                      "event": {
                        "type": "string",
                        "description": "event",
                        "example": "task:new"
                      },
                      "metaDataType": {
                        "type": "string",
                        "description": "metaDataType",
                        "example": "string"
                      },
                      "metaData": {
                        "type": "string",
                        "description": "metaData",
                        "example": "origin"
                      },
                      "limit": {
                        "type": "integer",
                        "description": "limit",
                        "format": "int32",
                        "example": 30
                      },
                      "lookBackDurationType": {
                        "type": "string",
                        "description": "lookBackDurationType",
                        "example": "days"
                      },
                      "lookBackPeriod": {
                        "type": "integer",
                        "description": "lookBackPeriod",
                        "format": "int32",
                        "example": 10
                      },
                      "aggregationMode": {
                        "type": "string",
                        "description": "aggregationMode",
                        "example": "Count"
                      },
                      "verbose": {
                        "type": "boolean",
                        "description": "verbose",
                        "example": true
                      },
                      "widgetAttributes": {
                        "type": "object",
                        "properties": {
                          "type": {
                            "type": "string",
                            "description": "type",
                            "example": "table"
                          }
                        },
                        "description": " WidgetAttributes",
                        "example": {
                          "type": "table"
                        },
                        "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                      },
                      "rules": {
                        "type": "object",
                        "properties": {
                          "type": {
                            "type": "string",
                            "description": "type",
                            "example": "nested"
                          },
                          "childrenRules": {
                            "type": "object",
                            "properties": {
                              "type": {
                                "type": "string",
                                "description": "type",
                                "example": "nested"
                              }
                            },
                            "description": "childrenRules",
                            "discriminator": {
                              "propertyName": "type"
                            }
                          }
                        },
                        "description": "Configuration details of the Rules based on which the Action will be triggered",
                        "example": {
                          "logic": "OR",
                          "args": [
                            "item buy,price,integer,Sum GT 100",
                            "item buy,sku,integer,Count GT 5"
                          ]
                        },
                        "discriminator": {
                          "propertyName": "type"
                        },
                        "$$ref": "#/components/schemas/RulesDocument"
                      }
                    },
                    "description": "Attributes under an ProfileViewTemplate",
                    "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
                  },
                  "result": {
                    "type": "string",
                    "description": "Result Object",
                    "example": "\"{\"success\"}\""
                  },
                  "error": {
                    "type": "string",
                    "description": "Error data",
                    "example": "failed"
                  },
                  "journeyEvents": {
                    "type": "array",
                    "description": "Journey Events",
                    "example": [
                      "testEvent"
                    ],
                    "items": {
                      "type": "string"
                    }
                  }
                },
                "$$ref": "#/components/schemas/ProgressiveProfileViewAttributes"
              }
            },
            "systemMetdata": {
              "type": "object",
              "properties": {
                "journeyActionTriggerHistories": {
                  "type": "array",
                  "items": {
                    "required": [
                      "actionId",
                      "doNotDisturbPeriod",
                      "triggeredAt"
                    ],
                    "type": "object",
                    "properties": {
                      "actionId": {
                        "type": "string",
                        "description": "Action Id",
                        "example": "3489032dsfhsdf34"
                      },
                      "triggeredAt": {
                        "type": "string",
                        "description": "Triggered Date",
                        "format": "date-time",
                        "example": "2022-10-18T04:21:34.124Z"
                      },
                      "doNotDisturbPeriod": {
                        "type": "string",
                        "description": "Do Not Disturb Period",
                        "example": "10"
                      }
                    },
                    "$$ref": "#/components/schemas/JourneyActionTriggerHistory"
                  }
                }
              },
              "description": "ProfileViewSystemMetdata",
              "$$ref": "#/components/schemas/ProfileViewSystemMetadata"
            },
            "timestamp": {
              "type": "string",
              "description": "TimeStamp",
              "example": "9ab65fdfcae0e10f"
            }
          },
          "description": "Create Or Update Progressive Profile View",
          "$$ref": "#/components/schemas/ProgressiveProfileViewModel"
        }
      }
    },
    "$$ref": "#/components/schemas/ProgressiveProfileViewStreamModel"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`404`** — Not Found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 3.9 Profile Creation and Insights: Historic Progressive Profile View By Template Name

**Endpoint:** `GET /v1/api/progressive-profile-view/workspace-id/{workspaceId}/identity/{identity}/template-name/{templateName}`

Get Historic Progressive Profile View in JDS. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_read or cjds:admin_org_write scopes or cjp:config_read or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `identity` | `path` | `string` | Yes | Identity |
| `templateName` | `path` | `string` | Yes | Template Name |

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace ID",
            "example": "ad72cae0e10f-417f-9974-417f-ad72cae0e10f"
          },
          "personId": {
            "type": "string",
            "description": "personId",
            "example": "642f1c56276e305287405167"
          },
          "templateId": {
            "type": "string",
            "description": "templateId",
            "example": "922f1c56276e305287405162"
          }
        },
        "$$ref": "#/components/schemas/ProgressiveProfileViewMetaDataModel"
      },
      "data": {
        "type": "array",
        "items": {
          "required": [
            "organizationId",
            "personId",
            "templateId",
            "workspaceId"
          ],
          "type": "object",
          "properties": {
            "workspaceId": {
              "type": "string",
              "description": "Workspace ID",
              "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "organizationId": {
              "type": "string",
              "description": "Organization ID",
              "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "personId": {
              "type": "string",
              "description": "Person ID",
              "example": "6ab65fdf12833j3iu"
            },
            "templateId": {
              "type": "string",
              "description": "Template ID",
              "example": "9ab65fdfcae0e10f"
            },
            "searchFilter": {
              "type": "string",
              "description": "search Filter",
              "example": "9ab65fdfcae0e10f"
            },
            "attributes": {
              "type": "array",
              "description": "Attributes",
              "items": {
                "type": "object",
                "properties": {
                  "queryTemplate": {
                    "type": "object",
                    "properties": {
                      "displayName": {
                        "type": "string",
                        "description": "displayName",
                        "example": "Name"
                      },
                      "version": {
                        "type": "string",
                        "description": "version",
                        "example": "1.1"
                      },
                      "event": {
                        "type": "string",
                        "description": "event",
                        "example": "task:new"
                      },
                      "metaDataType": {
                        "type": "string",
                        "description": "metaDataType",
                        "example": "string"
                      },
                      "metaData": {
                        "type": "string",
                        "description": "metaData",
                        "example": "origin"
                      },
                      "limit": {
                        "type": "integer",
                        "description": "limit",
                        "format": "int32",
                        "example": 30
                      },
                      "lookBackDurationType": {
                        "type": "string",
                        "description": "lookBackDurationType",
                        "example": "days"
                      },
                      "lookBackPeriod": {
                        "type": "integer",
                        "description": "lookBackPeriod",
                        "format": "int32",
                        "example": 10
                      },
                      "aggregationMode": {
                        "type": "string",
                        "description": "aggregationMode",
                        "example": "Count"
                      },
                      "verbose": {
                        "type": "boolean",
                        "description": "verbose",
                        "example": true
                      },
                      "widgetAttributes": {
                        "type": "object",
                        "properties": {
                          "type": {
                            "type": "string",
                            "description": "type",
                            "example": "table"
                          }
                        },
                        "description": " WidgetAttributes",
                        "example": {
                          "type": "table"
                        },
                        "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                      },
                      "rules": {
                        "type": "object",
                        "properties": {
                          "type": {
                            "type": "string",
                            "description": "type",
                            "example": "nested"
                          },
                          "childrenRules": {
                            "type": "object",
                            "properties": {
                              "type": {
                                "type": "string",
                                "description": "type",
                                "example": "nested"
                              }
                            },
                            "description": "childrenRules",
                            "discriminator": {
                              "propertyName": "type"
                            }
                          }
                        },
                        "description": "Configuration details of the Rules based on which the Action will be triggered",
                        "example": {
                          "logic": "OR",
                          "args": [
                            "item buy,price,integer,Sum GT 100",
                            "item buy,sku,integer,Count GT 5"
                          ]
                        },
                        "discriminator": {
                          "propertyName": "type"
                        },
                        "$$ref": "#/components/schemas/RulesDocument"
                      }
                    },
                    "description": "Attributes under an ProfileViewTemplate",
                    "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
                  },
                  "result": {
                    "type": "string",
                    "description": "Result Object",
                    "example": "\"{\"success\"}\""
                  },
                  "error": {
                    "type": "string",
                    "description": "Error data",
                    "example": "failed"
                  },
                  "journeyEvents": {
                    "type": "array",
                    "description": "Journey Events",
                    "example": [
                      "testEvent"
                    ],
                    "items": {
                      "type": "string"
                    }
                  }
                },
                "$$ref": "#/components/schemas/ProgressiveProfileViewAttributes"
              }
            },
            "systemMetdata": {
              "type": "object",
              "properties": {
                "journeyActionTriggerHistories": {
                  "type": "array",
                  "items": {
                    "required": [
                      "actionId",
                      "doNotDisturbPeriod",
                      "triggeredAt"
                    ],
                    "type": "object",
                    "properties": {
                      "actionId": {
                        "type": "string",
                        "description": "Action Id",
                        "example": "3489032dsfhsdf34"
                      },
                      "triggeredAt": {
                        "type": "string",
                        "description": "Triggered Date",
                        "format": "date-time",
                        "example": "2022-10-18T04:21:34.124Z"
                      },
                      "doNotDisturbPeriod": {
                        "type": "string",
                        "description": "Do Not Disturb Period",
                        "example": "10"
                      }
                    },
                    "$$ref": "#/components/schemas/JourneyActionTriggerHistory"
                  }
                }
              },
              "description": "ProfileViewSystemMetdata",
              "$$ref": "#/components/schemas/ProfileViewSystemMetadata"
            },
            "timestamp": {
              "type": "string",
              "description": "TimeStamp",
              "example": "9ab65fdfcae0e10f"
            }
          },
          "description": "Create Or Update Progressive Profile View",
          "$$ref": "#/components/schemas/ProgressiveProfileViewModel"
        }
      }
    },
    "$$ref": "#/components/schemas/ProgressiveProfileViewStreamModel"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`404`** — Not Found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 3.10 Profile Creation and Insights: Stream Events By Identity

**Endpoint:** `GET /v1/api/events/stream/workspace-id/{workspaceId}/identity/{identity}`

Real-time streaming enables API consumers to listen for events as it arrives as part of the Journey; these may be transformed, value-added/enriched, and ready to be consumed or forwarded to another destination. Optionally accepts filter and data parameters slice/dice further. 

Role and Scope: Requires id full admin role with cjds:admin_org_write or cjds:admin_org_read scope. Or requires any role with cjp:user, cjp:config_write or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `identity` | `path` | `string` | Yes | Person Identity.    In case the identity contains non-uri-encodable characters, eg: '+', '>' etc, you can URL-encode the same and then pass it as parameter. |
| `filter` | `query` | `string` | No | Optional filter which can be applied to the elements to be fetched.  This parameter uses the RSQL query syntax, a URI-friendly format for expressing criteria for filtering REST entities. For more information about RSQL in general, see [this reference](https://developer.here.com/documentation/data-client-library/dev_guide/client/rsql.html). For a list of supported operators, see this  [syntax guide](https://github.com/perplexhub/rsql-jpa-specification#rsql-syntax-reference). |
| `data` | `query` | `string` | No | Optional filter on data filed which can be applied to the elements to be fetched.  This parameter uses the RSQL query syntax, a URI-friendly format for expressing criteria for filtering REST entities. For more information about RSQL in general, see [this reference](https://developer.here.com/documentation/data-client-library/dev_guide/client/rsql.html). For a list of supported operators, see this [syntax guide](https://github.com/perplexhub/rsql-jpa-specification#rsql-syntax-reference). |

#### Responses

- **`200`** — Ok
  ```json
  {
    "required": [
      "data",
      "datacontenttype",
      "id",
      "identity",
      "identitytype",
      "source",
      "specversion",
      "type"
    ],
    "type": "object",
    "properties": {
      "id": {
        "type": "string",
        "description": "Event ID",
        "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "specversion": {
        "type": "string",
        "description": "Event Spec Version",
        "example": "1.0"
      },
      "type": {
        "type": "string",
        "description": "Event Type",
        "example": "com.cisco.wxcc.event.agent"
      },
      "source": {
        "type": "string",
        "description": "Event Source",
        "example": "/com/cisco/wxcc/123"
      },
      "time": {
        "type": "string",
        "description": "Event Time",
        "example": "2022-08-15T22:29:43.768Z"
      },
      "identity": {
        "type": "string",
        "description": "Identity",
        "example": "sjohndeo@cisco.com"
      },
      "identitytype": {
        "type": "string",
        "description": "Identity Type",
        "example": "email"
      },
      "previousidentity": {
        "type": "string",
        "description": "Previous Identity",
        "example": "sdeo@cisco.com"
      },
      "datacontenttype": {
        "type": "string",
        "description": "Event Data Content Type",
        "example": "application/json"
      },
      "data": {
        "type": "object",
        "properties": {
          "agentId": {
            "type": "string",
            "description": "Agent Id",
            "example": "109332be-7fc4-4d4d-9488-ebdb8e13b9bbe"
          },
          "destination": {
            "type": "string",
            "description": "destination",
            "example": "+12147651210"
          },
          "profileType": {
            "type": "string",
            "description": "profileType",
            "example": "BLENDED"
          },
          "currentState": {
            "type": "string",
            "description": "currentState",
            "example": "idle"
          },
          "idleCodeId": {
            "type": "string",
            "description": "idleCodeId",
            "example": "AXUr0jX9H5Tuplm_IxiC"
          },
          "createdTime": {
            "type": "string",
            "description": "createdTime",
            "example": "1645819554383"
          }
        },
        "description": "Event Data",
        "$$ref": "#/components/schemas/eventData"
      }
    },
    "description": "Journey Cloud Event Model",
    "$$ref": "#/components/schemas/JourneyCloudEventModel"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 3.11 Profile Creation and Insights: Stream Progressive profile Views By Template Id

**Endpoint:** `GET /v1/api/progressive-profile-view/stream/workspace-id/{workspaceId}/identity/{identity}/template-id/{templateId}`

Real-time streaming enables API consumers to listen for Progressive profile Views as it created/updated as part of the Journey; these may be transformed, value-added/enriched, and ready to be consumed or forwarded to another destination. 

Role and Scope: Requires id full admin role with cjds:admin_org_write or cjds:admin_org_read scope. Or requires any role with cjp:user, cjp:config_write or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `identity` | `path` | `string` | Yes | Identity to search Progressive Profile View for.    In case the identity contains non-uri-encodable characters, eg: '+', '>' etc, you can URL-encode the same and then pass it as parameter. |
| `templateId` | `path` | `string` | Yes | Template ID |

#### Responses

- **`200`** — Ok
  ```json
  {
    "required": [
      "organizationId",
      "personId",
      "templateId",
      "workspaceId"
    ],
    "type": "object",
    "properties": {
      "workspaceId": {
        "type": "string",
        "description": "Workspace ID",
        "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "organizationId": {
        "type": "string",
        "description": "Organization ID",
        "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "personId": {
        "type": "string",
        "description": "Person ID",
        "example": "6ab65fdf12833j3iu"
      },
      "templateId": {
        "type": "string",
        "description": "Template ID",
        "example": "9ab65fdfcae0e10f"
      },
      "searchFilter": {
        "type": "string",
        "description": "search Filter",
        "example": "9ab65fdfcae0e10f"
      },
      "attributes": {
        "type": "array",
        "description": "Attributes",
        "items": {
          "type": "object",
          "properties": {
            "queryTemplate": {
              "type": "object",
              "properties": {
                "displayName": {
                  "type": "string",
                  "description": "displayName",
                  "example": "Name"
                },
                "version": {
                  "type": "string",
                  "description": "version",
                  "example": "1.1"
                },
                "event": {
                  "type": "string",
                  "description": "event",
                  "example": "task:new"
                },
                "metaDataType": {
                  "type": "string",
                  "description": "metaDataType",
                  "example": "string"
                },
                "metaData": {
                  "type": "string",
                  "description": "metaData",
                  "example": "origin"
                },
                "limit": {
                  "type": "integer",
                  "description": "limit",
                  "format": "int32",
                  "example": 30
                },
                "lookBackDurationType": {
                  "type": "string",
                  "description": "lookBackDurationType",
                  "example": "days"
                },
                "lookBackPeriod": {
                  "type": "integer",
                  "description": "lookBackPeriod",
                  "format": "int32",
                  "example": 10
                },
                "aggregationMode": {
                  "type": "string",
                  "description": "aggregationMode",
                  "example": "Count"
                },
                "verbose": {
                  "type": "boolean",
                  "description": "verbose",
                  "example": true
                },
                "widgetAttributes": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "table"
                    }
                  },
                  "description": " WidgetAttributes",
                  "example": {
                    "type": "table"
                  },
                  "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                },
                "rules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    },
                    "childrenRules": {
                      "type": "object",
                      "properties": {
                        "type": {
                          "type": "string",
                          "description": "type",
                          "example": "nested"
                        }
                      },
                      "description": "childrenRules",
                      "discriminator": {
                        "propertyName": "type"
                      }
                    }
                  },
                  "description": "Configuration details of the Rules based on which the Action will be triggered",
                  "example": {
                    "logic": "OR",
                    "args": [
                      "item buy,price,integer,Sum GT 100",
                      "item buy,sku,integer,Count GT 5"
                    ]
                  },
                  "discriminator": {
                    "propertyName": "type"
                  },
                  "$$ref": "#/components/schemas/RulesDocument"
                }
              },
              "description": "Attributes under an ProfileViewTemplate",
              "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
            },
            "result": {
              "type": "string",
              "description": "Result Object",
              "example": "\"{\"success\"}\""
            },
            "error": {
              "type": "string",
              "description": "Error data",
              "example": "failed"
            },
            "journeyEvents": {
              "type": "array",
              "description": "Journey Events",
              "example": [
                "testEvent"
              ],
              "items": {
                "type": "string"
              }
            }
          },
          "$$ref": "#/components/schemas/ProgressiveProfileViewAttributes"
        }
      },
      "systemMetdata": {
        "type": "object",
        "properties": {
          "journeyActionTriggerHistories": {
            "type": "array",
            "items": {
              "required": [
                "actionId",
                "doNotDisturbPeriod",
                "triggeredAt"
              ],
              "type": "object",
              "properties": {
                "actionId": {
                  "type": "string",
                  "description": "Action Id",
                  "example": "3489032dsfhsdf34"
                },
                "triggeredAt": {
                  "type": "string",
                  "description": "Triggered Date",
                  "format": "date-time",
                  "example": "2022-10-18T04:21:34.124Z"
                },
                "doNotDisturbPeriod": {
                  "type": "string",
                  "description": "Do Not Disturb Period",
                  "example": "10"
                }
              },
              "$$ref": "#/components/schemas/JourneyActionTriggerHistory"
            }
          }
        },
        "description": "ProfileViewSystemMetdata",
        "$$ref": "#/components/schemas/ProfileViewSystemMetadata"
      },
      "timestamp": {
        "type": "string",
        "description": "TimeStamp",
        "example": "9ab65fdfcae0e10f"
      }
    },
    "description": "Create Or Update Progressive Profile View",
    "$$ref": "#/components/schemas/ProgressiveProfileViewModel"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 3.12 Profile Creation and Insights: Stream Progressive profile Views By Template Name

**Endpoint:** `GET /v1/api/progressive-profile-view/stream/workspace-id/{workspaceId}/identity/{identity}/template-name/{templateName}`

Real-time streaming enables API consumers to listen for Progressive profile Views as it created/updated as part of the Journey; these may be transformed, value-added/enriched, and ready to be consumed or forwarded to another destination. 

Role and Scope: Requires id full admin role with cjds:admin_org_write or cjds:admin_org_read scope. Or requires any role with cjp:user, cjp:config_write or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `identity` | `path` | `string` | Yes | Identity to search Progressive Profile View for.    In case the identity contains non-uri-encodable characters, eg: '+', '>' etc, you can URL-encode the same and then pass it as parameter. |
| `templateName` | `path` | `string` | Yes | Template Name |

#### Responses

- **`200`** — Ok
  ```json
  {
    "required": [
      "organizationId",
      "personId",
      "templateId",
      "workspaceId"
    ],
    "type": "object",
    "properties": {
      "workspaceId": {
        "type": "string",
        "description": "Workspace ID",
        "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "organizationId": {
        "type": "string",
        "description": "Organization ID",
        "example": "9ab65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "personId": {
        "type": "string",
        "description": "Person ID",
        "example": "6ab65fdf12833j3iu"
      },
      "templateId": {
        "type": "string",
        "description": "Template ID",
        "example": "9ab65fdfcae0e10f"
      },
      "searchFilter": {
        "type": "string",
        "description": "search Filter",
        "example": "9ab65fdfcae0e10f"
      },
      "attributes": {
        "type": "array",
        "description": "Attributes",
        "items": {
          "type": "object",
          "properties": {
            "queryTemplate": {
              "type": "object",
              "properties": {
                "displayName": {
                  "type": "string",
                  "description": "displayName",
                  "example": "Name"
                },
                "version": {
                  "type": "string",
                  "description": "version",
                  "example": "1.1"
                },
                "event": {
                  "type": "string",
                  "description": "event",
                  "example": "task:new"
                },
                "metaDataType": {
                  "type": "string",
                  "description": "metaDataType",
                  "example": "string"
                },
                "metaData": {
                  "type": "string",
                  "description": "metaData",
                  "example": "origin"
                },
                "limit": {
                  "type": "integer",
                  "description": "limit",
                  "format": "int32",
                  "example": 30
                },
                "lookBackDurationType": {
                  "type": "string",
                  "description": "lookBackDurationType",
                  "example": "days"
                },
                "lookBackPeriod": {
                  "type": "integer",
                  "description": "lookBackPeriod",
                  "format": "int32",
                  "example": 10
                },
                "aggregationMode": {
                  "type": "string",
                  "description": "aggregationMode",
                  "example": "Count"
                },
                "verbose": {
                  "type": "boolean",
                  "description": "verbose",
                  "example": true
                },
                "widgetAttributes": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "table"
                    }
                  },
                  "description": " WidgetAttributes",
                  "example": {
                    "type": "table"
                  },
                  "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                },
                "rules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    },
                    "childrenRules": {
                      "type": "object",
                      "properties": {
                        "type": {
                          "type": "string",
                          "description": "type",
                          "example": "nested"
                        }
                      },
                      "description": "childrenRules",
                      "discriminator": {
                        "propertyName": "type"
                      }
                    }
                  },
                  "description": "Configuration details of the Rules based on which the Action will be triggered",
                  "example": {
                    "logic": "OR",
                    "args": [
                      "item buy,price,integer,Sum GT 100",
                      "item buy,sku,integer,Count GT 5"
                    ]
                  },
                  "discriminator": {
                    "propertyName": "type"
                  },
                  "$$ref": "#/components/schemas/RulesDocument"
                }
              },
              "description": "Attributes under an ProfileViewTemplate",
              "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
            },
            "result": {
              "type": "string",
              "description": "Result Object",
              "example": "\"{\"success\"}\""
            },
            "error": {
              "type": "string",
              "description": "Error data",
              "example": "failed"
            },
            "journeyEvents": {
              "type": "array",
              "description": "Journey Events",
              "example": [
                "testEvent"
              ],
              "items": {
                "type": "string"
              }
            }
          },
          "$$ref": "#/components/schemas/ProgressiveProfileViewAttributes"
        }
      },
      "systemMetdata": {
        "type": "object",
        "properties": {
          "journeyActionTriggerHistories": {
            "type": "array",
            "items": {
              "required": [
                "actionId",
                "doNotDisturbPeriod",
                "triggeredAt"
              ],
              "type": "object",
              "properties": {
                "actionId": {
                  "type": "string",
                  "description": "Action Id",
                  "example": "3489032dsfhsdf34"
                },
                "triggeredAt": {
                  "type": "string",
                  "description": "Triggered Date",
                  "format": "date-time",
                  "example": "2022-10-18T04:21:34.124Z"
                },
                "doNotDisturbPeriod": {
                  "type": "string",
                  "description": "Do Not Disturb Period",
                  "example": "10"
                }
              },
              "$$ref": "#/components/schemas/JourneyActionTriggerHistory"
            }
          }
        },
        "description": "ProfileViewSystemMetdata",
        "$$ref": "#/components/schemas/ProfileViewSystemMetadata"
      },
      "timestamp": {
        "type": "string",
        "description": "TimeStamp",
        "example": "9ab65fdfcae0e10f"
      }
    },
    "description": "Create Or Update Progressive Profile View",
    "$$ref": "#/components/schemas/ProgressiveProfileViewModel"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 3.13 Profile Creation and Insights: Update existing ProfileViewTemplate

**Endpoint:** `PUT /admin/v1/api/profile-view-template/workspace-id/{workspaceId}/template-id/{templateId}`

Update existing Profile View Template in JDS. 

Role and Scope: Requires id full admin or any role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |

#### Request Body Schema

```json
{
  "required": [
    "attributes",
    "name"
  ],
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "description": "Template Name",
      "example": "sample-template"
    },
    "attributes": {
      "type": "array",
      "items": {
        "required": [
          "aggregationMode",
          "displayName",
          "event",
          "limit",
          "lookBackDurationType",
          "lookBackPeriod",
          "metaData",
          "metaDataType",
          "verbose",
          "version"
        ],
        "type": "object",
        "properties": {
          "displayName": {
            "type": "string",
            "description": "displayName",
            "example": "Name"
          },
          "version": {
            "type": "string",
            "description": "version",
            "example": "1.1"
          },
          "event": {
            "type": "string",
            "description": "event",
            "example": "task:new"
          },
          "metaDataType": {
            "type": "string",
            "description": "metaDataType",
            "example": "string"
          },
          "metaData": {
            "type": "string",
            "description": "metaData",
            "example": "origin"
          },
          "limit": {
            "minimum": 0,
            "type": "integer",
            "description": "limit",
            "format": "int32",
            "example": 30
          },
          "lookBackDurationType": {
            "type": "string",
            "description": "lookBackDurationType",
            "example": "days"
          },
          "lookBackPeriod": {
            "minimum": 1,
            "type": "integer",
            "description": "lookBackPeriod",
            "format": "int32",
            "example": 10
          },
          "aggregationMode": {
            "type": "string",
            "description": "aggregationMode",
            "example": "Count"
          },
          "verbose": {
            "type": "boolean",
            "description": "verbose",
            "example": true
          },
          "widgetAttributes": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "description": "type",
                "example": "table"
              }
            },
            "description": "Create or Update WidgetAttributes",
            "example": {
              "type": "table"
            },
            "$$ref": "#/components/schemas/WidgetAttributesRequestModel"
          },
          "rules": {
            "type": "object",
            "description": "Configuration details of the Rules",
            "properties": {
              "logic": {
                "type": "string",
                "description": "logic",
                "example": "OR"
              },
              "args": {
                "type": "array",
                "description": "Arguments",
                "example": [
                  "item buy,price,integer,Sum GT 100",
                  "item buy,sku,integer,Count GT 5"
                ],
                "items": {
                  "type": "string"
                }
              }
            },
            "$$ref": "#/components/schemas/Rules"
          }
        },
        "description": "Create or Update Attribute of a ProfileViewTemplate",
        "$$ref": "#/components/schemas/ProfileViewAttributeRequestModel"
      }
    }
  },
  "description": "Create Or Update Template",
  "$$ref": "#/components/schemas/CreateOrUpdateTemplateModel"
}
```

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response ",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "id": {
            "type": "string",
            "description": "Profile View Template Id",
            "example": "638505f32332c8200dac025e"
          },
          "name": {
            "type": "string",
            "description": "Template Name",
            "example": "sample-template"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace Id",
            "example": "Customer-Journey-Widget"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization Id",
            "example": "Demo Assure"
          },
          "attributes": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "displayName": {
                  "type": "string",
                  "description": "displayName",
                  "example": "Name"
                },
                "version": {
                  "type": "string",
                  "description": "version",
                  "example": "1.1"
                },
                "event": {
                  "type": "string",
                  "description": "event",
                  "example": "task:new"
                },
                "metaDataType": {
                  "type": "string",
                  "description": "metaDataType",
                  "example": "string"
                },
                "metaData": {
                  "type": "string",
                  "description": "metaData",
                  "example": "origin"
                },
                "limit": {
                  "type": "integer",
                  "description": "limit",
                  "format": "int32",
                  "example": 30
                },
                "lookBackDurationType": {
                  "type": "string",
                  "description": "lookBackDurationType",
                  "example": "days"
                },
                "lookBackPeriod": {
                  "type": "integer",
                  "description": "lookBackPeriod",
                  "format": "int32",
                  "example": 10
                },
                "aggregationMode": {
                  "type": "string",
                  "description": "aggregationMode",
                  "example": "Count"
                },
                "verbose": {
                  "type": "boolean",
                  "description": "verbose",
                  "example": true
                },
                "widgetAttributes": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "table"
                    }
                  },
                  "description": " WidgetAttributes",
                  "example": {
                    "type": "table"
                  },
                  "$$ref": "#/components/schemas/WidgetAttributesResponseModel"
                },
                "rules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    },
                    "childrenRules": {
                      "type": "object",
                      "properties": {
                        "type": {
                          "type": "string",
                          "description": "type",
                          "example": "nested"
                        }
                      },
                      "description": "childrenRules",
                      "discriminator": {
                        "propertyName": "type"
                      }
                    }
                  },
                  "description": "Configuration details of the Rules based on which the Action will be triggered",
                  "example": {
                    "logic": "OR",
                    "args": [
                      "item buy,price,integer,Sum GT 100",
                      "item buy,sku,integer,Count GT 5"
                    ]
                  },
                  "discriminator": {
                    "propertyName": "type"
                  },
                  "$$ref": "#/components/schemas/RulesDocument"
                }
              },
              "description": "Attributes under an ProfileViewTemplate",
              "$$ref": "#/components/schemas/ProfileViewAttributeResponseModel"
            }
          }
        },
        "description": "Template Response Model",
        "$$ref": "#/components/schemas/TemplateResponseModel"
      }
    },
    "$$ref": "#/components/schemas/ProfileResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

## 4. Journey: Subscription

### 4.1 Subscription: Create WXCC Subscription

**Endpoint:** `POST /admin/v1/api/wxcc-subscription/workspace-id/{workspaceId}`

Create WXCC Subscription in JDS. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_write or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Responses

- **`201`** — Created
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "array",
        "description": "Data part of the response",
        "items": {
          "required": [
            "createdTime",
            "description",
            "destinationUrl",
            "eventTypes",
            "id",
            "lastUpdatedTime",
            "name",
            "status"
          ],
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "description": "Subscription ID",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "name": {
              "type": "string",
              "description": "Subscription Name",
              "example": "CareHybrid WXCC Subscription"
            },
            "description": {
              "type": "string",
              "description": "Subscription Description",
              "example": "This is for carehybrid subscription"
            },
            "eventTypes": {
              "type": "array",
              "description": "Event Types to be subscribed",
              "example": [
                "task:*",
                "agent:*"
              ],
              "items": {
                "type": "string"
              }
            },
            "destinationUrl": {
              "type": "string",
              "description": "Destination URL",
              "example": "https://uswest-nonprod.cjaas.cisco.com/events/v1/journey/wxcc-callback"
            },
            "createdTime": {
              "type": "integer",
              "description": "Created Time",
              "format": "int64",
              "example": 1669165699
            },
            "status": {
              "type": "string",
              "description": "Status",
              "example": "active"
            },
            "lastUpdatedTime": {
              "type": "integer",
              "description": "Last Updated Time",
              "format": "int64",
              "example": 1669165699
            }
          },
          "description": "WXCC Subscription Response Model",
          "$$ref": "#/components/schemas/WXCCSubscriptionResponseModel"
        }
      }
    },
    "$$ref": "#/components/schemas/WXCCSubscriptionResponseList"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 4.2 Subscription: Delete WXCC Subscription

**Endpoint:** `DELETE /admin/v1/api/wxcc-subscription/workspace-id/{workspaceId}`

Delete WXCC Subscription in JDS. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_write or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Responses

- **`200`** — No Content
  ```json
  {
    "type": "string"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 4.3 Subscription: Get WXCC Subscription

**Endpoint:** `GET /admin/v1/api/wxcc-subscription/workspace-id/{workspaceId}`

Get WXCC Subscription in JDS. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_read or cjds:admin_org_write scopes or cjp:config_read or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "array",
        "description": "Data part of the response",
        "items": {
          "required": [
            "createdTime",
            "description",
            "destinationUrl",
            "eventTypes",
            "id",
            "lastUpdatedTime",
            "name",
            "status"
          ],
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "description": "Subscription ID",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "name": {
              "type": "string",
              "description": "Subscription Name",
              "example": "CareHybrid WXCC Subscription"
            },
            "description": {
              "type": "string",
              "description": "Subscription Description",
              "example": "This is for carehybrid subscription"
            },
            "eventTypes": {
              "type": "array",
              "description": "Event Types to be subscribed",
              "example": [
                "task:*",
                "agent:*"
              ],
              "items": {
                "type": "string"
              }
            },
            "destinationUrl": {
              "type": "string",
              "description": "Destination URL",
              "example": "https://uswest-nonprod.cjaas.cisco.com/events/v1/journey/wxcc-callback"
            },
            "createdTime": {
              "type": "integer",
              "description": "Created Time",
              "format": "int64",
              "example": 1669165699
            },
            "status": {
              "type": "string",
              "description": "Status",
              "example": "active"
            },
            "lastUpdatedTime": {
              "type": "integer",
              "description": "Last Updated Time",
              "format": "int64",
              "example": 1669165699
            }
          },
          "description": "WXCC Subscription Response Model",
          "$$ref": "#/components/schemas/WXCCSubscriptionResponseModel"
        }
      }
    },
    "$$ref": "#/components/schemas/WXCCSubscriptionResponseList"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

## 5. Journey: Trigger Actions

### 5.1 Trigger Actions: Create a new  Journey Action

**Endpoint:** `POST /admin/v1/api/journey-actions/workspace-id/{workspaceId}/template-id/{templateId}`

Create a new Journey Action in JDS. 

 **Role and Scope**: It requires id full admin or any role with cjp:config_write scope.

 **Sample Input for Creating new Journey action**: 
  ```
  {
    "name": "Closed Queue Action",
    "cooldownPeriodInMinutes": 1,
    "rules": {
      "logic": "SINGLE",
      "condition": "Closed Queue,category,string,Value GTE 2"
    },
    "actionTriggers": [
      {
        "type": "Webhook",
        "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
        "attributes": {
          "httpverb": "post",
          "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
        }
      }
    ],
    "isActive": true
  }
 ```
The action trigger's evaluation process is predicated on the progressive profile that has been established. 
In this specific action trigger, the rule assessment verifies whether the progressive profile value from the prior template evaluation was in excess of 2. 
If this condition is met, the webhook is subsequently activated.


Prior to rule evaluation for actions, several conditions must be satisfied. 
Firstly, the event associated with the template must align with the rule event, which, in this case, is 'Closed Queue'. 
Secondly, the metadata assigned to the template must correspond with the metadata set by the rules, which in this context, is 'category'. 
Thirdly, the aggregation mode of the template must be equivalent to the rules' aggregation mode, which is 'value' in this instance. 
Finally, the operator of the template's aggregation mode must match those defined for 'value'. 
In this scenario, it is 'GTE' (greater than or equal), which is an accepted value for 'value'.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |

#### Request Body Schema

```json
{
  "required": [
    "name",
    "rules"
  ],
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "description": "Name",
      "example": "sample-action"
    },
    "cooldownPeriodInMinutes": {
      "type": "integer",
      "description": "Cooldown Period In Minutes",
      "format": "int32",
      "example": 10
    },
    "rules": {
      "type": "object",
      "description": "Configuration details of the Rules",
      "properties": {
        "logic": {
          "type": "string",
          "description": "logic",
          "example": "OR"
        },
        "args": {
          "type": "array",
          "description": "Arguments",
          "example": [
            "item buy,price,integer,Sum GT 100",
            "item buy,sku,integer,Count GT 5"
          ],
          "items": {
            "type": "string"
          }
        }
      },
      "$$ref": "#/components/schemas/Rules"
    },
    "actionTriggers": {
      "type": "array",
      "example": [
        {
          "type": "Webhook",
          "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
          "attributes": {
            "httpverb": "post",
            "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
          }
        }
      ],
      "items": {
        "required": [
          "type"
        ],
        "type": "object",
        "properties": {
          "type": {
            "type": "string",
            "description": "Type",
            "example": "Webhook"
          }
        },
        "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
      }
    },
    "isActive": {
      "type": "boolean",
      "description": "Is Journey Action Configuration Active",
      "example": true
    }
  },
  "description": "Create a new, or Update and existing Journey Action",
  "$$ref": "#/components/schemas/JourneyActionConfigurationUpsertRequestModel"
}
```

#### Responses

- **`201`** — Accepted
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "id": {
            "type": "string",
            "description": "Journey Action Id",
            "example": "638505f32332c8200dac025e"
          },
          "name": {
            "type": "string",
            "description": "Journey Action Name",
            "example": "sample-action"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization Id",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace Id",
            "example": "6384d9021f6a5331f6cc4cf9"
          },
          "isActive": {
            "type": "boolean",
            "description": "Is Journey Action Configuration Active",
            "example": true
          },
          "templateId": {
            "type": "string",
            "description": "Profile View Template ID",
            "example": "637e72bc474c2a5b5f0eeeer"
          },
          "cooldownPeriodInMinutes": {
            "type": "integer",
            "description": "Cooldown Period In Minutes",
            "format": "int32",
            "example": 10
          },
          "rules": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "description": "type",
                "example": "nested"
              },
              "childrenRules": {
                "type": "object",
                "properties": {
                  "type": {
                    "type": "string",
                    "description": "type",
                    "example": "nested"
                  }
                },
                "description": "childrenRules",
                "discriminator": {
                  "propertyName": "type"
                }
              }
            },
            "description": "Configuration details of the Rules based on which the Action will be triggered",
            "example": {
              "logic": "OR",
              "args": [
                "item buy,price,integer,Sum GT 100",
                "item buy,sku,integer,Count GT 5"
              ]
            },
            "discriminator": {
              "propertyName": "type"
            },
            "$$ref": "#/components/schemas/RulesDocument"
          },
          "actionTriggers": {
            "type": "array",
            "example": [
              {
                "type": "Webhook",
                "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
                "attributes": {
                  "httpverb": "post",
                  "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
                }
              }
            ],
            "items": {
              "required": [
                "type"
              ],
              "type": "object",
              "properties": {
                "type": {
                  "type": "string",
                  "description": "Type",
                  "example": "Webhook"
                }
              },
              "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
            }
          }
        },
        "description": "Journey Action Configuration Response Model",
        "$$ref": "#/components/schemas/JourneyActionConfigResponseModel"
      }
    },
    "$$ref": "#/components/schemas/JourneyActionResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 5.2 Trigger Actions: Delete Journey Action configuration By ActionId

**Endpoint:** `DELETE /admin/v1/api/journey-actions/workspace-id/{workspaceId}/template-id/{templateId}/action-id/{actionId}`

Delete Journey Action configuration By ActionId in JDS. 

Role and Scope: It requires id full admin role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |
| `actionId` | `path` | `string` | Yes | Action ID |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "createdAt": {
        "type": "string",
        "description": "Created Timestamp",
        "example": "2022-10-18T04:21:34.124Z"
      },
      "createdBy": {
        "type": "string",
        "description": "Created By",
        "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "updatedAt": {
        "type": "string",
        "description": "Updated Timestamp",
        "example": "2022-10-18T04:21:34.124Z"
      },
      "updatedBy": {
        "type": "string",
        "description": "Updated By",
        "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "id": {
        "type": "string",
        "description": "Journey Action Id",
        "example": "638505f32332c8200dac025e"
      },
      "name": {
        "type": "string",
        "description": "Journey Action Name",
        "example": "sample-action"
      },
      "organizationId": {
        "type": "string",
        "description": "Organization Id",
        "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
      },
      "workspaceId": {
        "type": "string",
        "description": "Workspace Id",
        "example": "6384d9021f6a5331f6cc4cf9"
      },
      "isActive": {
        "type": "boolean",
        "description": "Is Journey Action Configuration Active",
        "example": true
      },
      "templateId": {
        "type": "string",
        "description": "Profile View Template ID",
        "example": "637e72bc474c2a5b5f0eeeer"
      },
      "cooldownPeriodInMinutes": {
        "type": "integer",
        "description": "Cooldown Period In Minutes",
        "format": "int32",
        "example": 10
      },
      "rules": {
        "type": "object",
        "properties": {
          "type": {
            "type": "string",
            "description": "type",
            "example": "nested"
          },
          "childrenRules": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "description": "type",
                "example": "nested"
              }
            },
            "description": "childrenRules",
            "discriminator": {
              "propertyName": "type"
            }
          }
        },
        "description": "Configuration details of the Rules based on which the Action will be triggered",
        "example": {
          "logic": "OR",
          "args": [
            "item buy,price,integer,Sum GT 100",
            "item buy,sku,integer,Count GT 5"
          ]
        },
        "discriminator": {
          "propertyName": "type"
        },
        "$$ref": "#/components/schemas/RulesDocument"
      },
      "actionTriggers": {
        "type": "array",
        "example": [
          {
            "type": "Webhook",
            "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
            "attributes": {
              "httpverb": "post",
              "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
            }
          }
        ],
        "items": {
          "required": [
            "type"
          ],
          "type": "object",
          "properties": {
            "type": {
              "type": "string",
              "description": "Type",
              "example": "Webhook"
            }
          },
          "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
        }
      }
    },
    "description": "Journey Action Configuration Response Model",
    "$$ref": "#/components/schemas/JourneyActionConfigResponseModel"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 5.3 Trigger Actions: Get all Journey Actions

**Endpoint:** `GET /admin/v1/api/journey-actions/workspace-id/{workspaceId}`

Get all Journey Actions in JDS. 

Role and Scope: Requires id full admin or any role with cjp:config_write or cjp:config_read scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `sortBy` | `query` | `string` | No | Sort By Field |
| `sort` | `query` | `string` | No | Sort direction |
| `page` | `query` | `integer` | No | Index of the page of results to be fetched.  Results are returned in blocks of pageSize elements. This parameter specifies which page number to retrieve. The page numbering starts with 0. |
| `pageSize` | `query` | `integer` | No | Number of items to be displayed on a page. |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "array",
        "description": "Data part of the response",
        "items": {
          "type": "object",
          "properties": {
            "createdAt": {
              "type": "string",
              "description": "Created Timestamp",
              "example": "2022-10-18T04:21:34.124Z"
            },
            "createdBy": {
              "type": "string",
              "description": "Created By",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "updatedAt": {
              "type": "string",
              "description": "Updated Timestamp",
              "example": "2022-10-18T04:21:34.124Z"
            },
            "updatedBy": {
              "type": "string",
              "description": "Updated By",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "id": {
              "type": "string",
              "description": "Journey Action Id",
              "example": "638505f32332c8200dac025e"
            },
            "name": {
              "type": "string",
              "description": "Journey Action Name",
              "example": "sample-action"
            },
            "organizationId": {
              "type": "string",
              "description": "Organization Id",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "workspaceId": {
              "type": "string",
              "description": "Workspace Id",
              "example": "6384d9021f6a5331f6cc4cf9"
            },
            "isActive": {
              "type": "boolean",
              "description": "Is Journey Action Configuration Active",
              "example": true
            },
            "templateId": {
              "type": "string",
              "description": "Profile View Template ID",
              "example": "637e72bc474c2a5b5f0eeeer"
            },
            "cooldownPeriodInMinutes": {
              "type": "integer",
              "description": "Cooldown Period In Minutes",
              "format": "int32",
              "example": 10
            },
            "rules": {
              "type": "object",
              "properties": {
                "type": {
                  "type": "string",
                  "description": "type",
                  "example": "nested"
                },
                "childrenRules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    }
                  },
                  "description": "childrenRules",
                  "discriminator": {
                    "propertyName": "type"
                  }
                }
              },
              "description": "Configuration details of the Rules based on which the Action will be triggered",
              "example": {
                "logic": "OR",
                "args": [
                  "item buy,price,integer,Sum GT 100",
                  "item buy,sku,integer,Count GT 5"
                ]
              },
              "discriminator": {
                "propertyName": "type"
              },
              "$$ref": "#/components/schemas/RulesDocument"
            },
            "actionTriggers": {
              "type": "array",
              "example": [
                {
                  "type": "Webhook",
                  "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
                  "attributes": {
                    "httpverb": "post",
                    "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
                  }
                }
              ],
              "items": {
                "required": [
                  "type"
                ],
                "type": "object",
                "properties": {
                  "type": {
                    "type": "string",
                    "description": "Type",
                    "example": "Webhook"
                  }
                },
                "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
              }
            }
          },
          "description": "Journey Action Configuration Response Model",
          "$$ref": "#/components/schemas/JourneyActionConfigResponseModel"
        }
      }
    },
    "$$ref": "#/components/schemas/JourneyActionGetResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 5.4 Trigger Actions: Get all Journey Actions for a template

**Endpoint:** `GET /admin/v1/api/journey-actions/workspace-id/{workspaceId}/template-id/{templateId}`

Get all Journey Actions for a template in JDS. 

Role and Scope: It requires id full admin or any role with cjp:config_read or cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "array",
        "description": "Data part of the response",
        "items": {
          "type": "object",
          "properties": {
            "createdAt": {
              "type": "string",
              "description": "Created Timestamp",
              "example": "2022-10-18T04:21:34.124Z"
            },
            "createdBy": {
              "type": "string",
              "description": "Created By",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "updatedAt": {
              "type": "string",
              "description": "Updated Timestamp",
              "example": "2022-10-18T04:21:34.124Z"
            },
            "updatedBy": {
              "type": "string",
              "description": "Updated By",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "id": {
              "type": "string",
              "description": "Journey Action Id",
              "example": "638505f32332c8200dac025e"
            },
            "name": {
              "type": "string",
              "description": "Journey Action Name",
              "example": "sample-action"
            },
            "organizationId": {
              "type": "string",
              "description": "Organization Id",
              "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
            },
            "workspaceId": {
              "type": "string",
              "description": "Workspace Id",
              "example": "6384d9021f6a5331f6cc4cf9"
            },
            "isActive": {
              "type": "boolean",
              "description": "Is Journey Action Configuration Active",
              "example": true
            },
            "templateId": {
              "type": "string",
              "description": "Profile View Template ID",
              "example": "637e72bc474c2a5b5f0eeeer"
            },
            "cooldownPeriodInMinutes": {
              "type": "integer",
              "description": "Cooldown Period In Minutes",
              "format": "int32",
              "example": 10
            },
            "rules": {
              "type": "object",
              "properties": {
                "type": {
                  "type": "string",
                  "description": "type",
                  "example": "nested"
                },
                "childrenRules": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "description": "type",
                      "example": "nested"
                    }
                  },
                  "description": "childrenRules",
                  "discriminator": {
                    "propertyName": "type"
                  }
                }
              },
              "description": "Configuration details of the Rules based on which the Action will be triggered",
              "example": {
                "logic": "OR",
                "args": [
                  "item buy,price,integer,Sum GT 100",
                  "item buy,sku,integer,Count GT 5"
                ]
              },
              "discriminator": {
                "propertyName": "type"
              },
              "$$ref": "#/components/schemas/RulesDocument"
            },
            "actionTriggers": {
              "type": "array",
              "example": [
                {
                  "type": "Webhook",
                  "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
                  "attributes": {
                    "httpverb": "post",
                    "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
                  }
                }
              ],
              "items": {
                "required": [
                  "type"
                ],
                "type": "object",
                "properties": {
                  "type": {
                    "type": "string",
                    "description": "Type",
                    "example": "Webhook"
                  }
                },
                "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
              }
            }
          },
          "description": "Journey Action Configuration Response Model",
          "$$ref": "#/components/schemas/JourneyActionConfigResponseModel"
        }
      }
    },
    "$$ref": "#/components/schemas/JourneyActionGetResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 5.5 Trigger Actions: Get specific Journey Action By ActionId

**Endpoint:** `GET /admin/v1/api/journey-actions/workspace-id/{workspaceId}/template-id/{templateId}/action-id/{actionId}`

Get specific Journey Action By ActionId in JDS. 

Role and Scope: It requires id full admin role with cjp:config_read or cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |
| `actionId` | `path` | `string` | Yes | Action ID |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "id": {
            "type": "string",
            "description": "Journey Action Id",
            "example": "638505f32332c8200dac025e"
          },
          "name": {
            "type": "string",
            "description": "Journey Action Name",
            "example": "sample-action"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization Id",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace Id",
            "example": "6384d9021f6a5331f6cc4cf9"
          },
          "isActive": {
            "type": "boolean",
            "description": "Is Journey Action Configuration Active",
            "example": true
          },
          "templateId": {
            "type": "string",
            "description": "Profile View Template ID",
            "example": "637e72bc474c2a5b5f0eeeer"
          },
          "cooldownPeriodInMinutes": {
            "type": "integer",
            "description": "Cooldown Period In Minutes",
            "format": "int32",
            "example": 10
          },
          "rules": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "description": "type",
                "example": "nested"
              },
              "childrenRules": {
                "type": "object",
                "properties": {
                  "type": {
                    "type": "string",
                    "description": "type",
                    "example": "nested"
                  }
                },
                "description": "childrenRules",
                "discriminator": {
                  "propertyName": "type"
                }
              }
            },
            "description": "Configuration details of the Rules based on which the Action will be triggered",
            "example": {
              "logic": "OR",
              "args": [
                "item buy,price,integer,Sum GT 100",
                "item buy,sku,integer,Count GT 5"
              ]
            },
            "discriminator": {
              "propertyName": "type"
            },
            "$$ref": "#/components/schemas/RulesDocument"
          },
          "actionTriggers": {
            "type": "array",
            "example": [
              {
                "type": "Webhook",
                "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
                "attributes": {
                  "httpverb": "post",
                  "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
                }
              }
            ],
            "items": {
              "required": [
                "type"
              ],
              "type": "object",
              "properties": {
                "type": {
                  "type": "string",
                  "description": "Type",
                  "example": "Webhook"
                }
              },
              "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
            }
          }
        },
        "description": "Journey Action Configuration Response Model",
        "$$ref": "#/components/schemas/JourneyActionConfigResponseModel"
      }
    },
    "$$ref": "#/components/schemas/JourneyActionResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 5.6 Trigger Actions: Get specific Journey Action By Name

**Endpoint:** `GET /admin/v1/api/journey-actions/workspace-id/{workspaceId}/template-id/{templateId}/action-name/{actionName}`

Get specific Journey Action By Name in JDS. 

Role and Scope:It requires id full admin or any role with cjp:config_read or cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |
| `actionName` | `path` | `string` | Yes | Action Name |

#### Responses

- **`200`** — Success
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "id": {
            "type": "string",
            "description": "Journey Action Id",
            "example": "638505f32332c8200dac025e"
          },
          "name": {
            "type": "string",
            "description": "Journey Action Name",
            "example": "sample-action"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization Id",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace Id",
            "example": "6384d9021f6a5331f6cc4cf9"
          },
          "isActive": {
            "type": "boolean",
            "description": "Is Journey Action Configuration Active",
            "example": true
          },
          "templateId": {
            "type": "string",
            "description": "Profile View Template ID",
            "example": "637e72bc474c2a5b5f0eeeer"
          },
          "cooldownPeriodInMinutes": {
            "type": "integer",
            "description": "Cooldown Period In Minutes",
            "format": "int32",
            "example": 10
          },
          "rules": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "description": "type",
                "example": "nested"
              },
              "childrenRules": {
                "type": "object",
                "properties": {
                  "type": {
                    "type": "string",
                    "description": "type",
                    "example": "nested"
                  }
                },
                "description": "childrenRules",
                "discriminator": {
                  "propertyName": "type"
                }
              }
            },
            "description": "Configuration details of the Rules based on which the Action will be triggered",
            "example": {
              "logic": "OR",
              "args": [
                "item buy,price,integer,Sum GT 100",
                "item buy,sku,integer,Count GT 5"
              ]
            },
            "discriminator": {
              "propertyName": "type"
            },
            "$$ref": "#/components/schemas/RulesDocument"
          },
          "actionTriggers": {
            "type": "array",
            "example": [
              {
                "type": "Webhook",
                "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
                "attributes": {
                  "httpverb": "post",
                  "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
                }
              }
            ],
            "items": {
              "required": [
                "type"
              ],
              "type": "object",
              "properties": {
                "type": {
                  "type": "string",
                  "description": "Type",
                  "example": "Webhook"
                }
              },
              "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
            }
          }
        },
        "description": "Journey Action Configuration Response Model",
        "$$ref": "#/components/schemas/JourneyActionConfigResponseModel"
      }
    },
    "$$ref": "#/components/schemas/JourneyActionResponse"
  }
  ```
- **`404`** — Not found
- **`500`** — Internal error

---

### 5.7 Trigger Actions: Update existing Journey Action

**Endpoint:** `PUT /admin/v1/api/journey-actions/workspace-id/{workspaceId}/template-id/{templateId}/action-id/{actionId}`

Update existing Journey Action in JDS. 

Role and Scope: It requires id full admin or any role with cjp:config_write scope.

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |
| `templateId` | `path` | `string` | Yes | Template ID |
| `actionId` | `path` | `string` | Yes | Action ID |

#### Request Body Schema

```json
{
  "required": [
    "name",
    "rules"
  ],
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "description": "Name",
      "example": "sample-action"
    },
    "cooldownPeriodInMinutes": {
      "type": "integer",
      "description": "Cooldown Period In Minutes",
      "format": "int32",
      "example": 10
    },
    "rules": {
      "type": "object",
      "description": "Configuration details of the Rules",
      "properties": {
        "logic": {
          "type": "string",
          "description": "logic",
          "example": "OR"
        },
        "args": {
          "type": "array",
          "description": "Arguments",
          "example": [
            "item buy,price,integer,Sum GT 100",
            "item buy,sku,integer,Count GT 5"
          ],
          "items": {
            "type": "string"
          }
        }
      },
      "$$ref": "#/components/schemas/Rules"
    },
    "actionTriggers": {
      "type": "array",
      "example": [
        {
          "type": "Webhook",
          "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
          "attributes": {
            "httpverb": "post",
            "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
          }
        }
      ],
      "items": {
        "required": [
          "type"
        ],
        "type": "object",
        "properties": {
          "type": {
            "type": "string",
            "description": "Type",
            "example": "Webhook"
          }
        },
        "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
      }
    },
    "isActive": {
      "type": "boolean",
      "description": "Is Journey Action Configuration Active",
      "example": true
    }
  },
  "description": "Create a new, or Update and existing Journey Action",
  "$$ref": "#/components/schemas/JourneyActionConfigurationUpsertRequestModel"
}
```

#### Responses

- **`201`** — Accepted
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "id": {
            "type": "string",
            "description": "Journey Action Id",
            "example": "638505f32332c8200dac025e"
          },
          "name": {
            "type": "string",
            "description": "Journey Action Name",
            "example": "sample-action"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization Id",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "workspaceId": {
            "type": "string",
            "description": "Workspace Id",
            "example": "6384d9021f6a5331f6cc4cf9"
          },
          "isActive": {
            "type": "boolean",
            "description": "Is Journey Action Configuration Active",
            "example": true
          },
          "templateId": {
            "type": "string",
            "description": "Profile View Template ID",
            "example": "637e72bc474c2a5b5f0eeeer"
          },
          "cooldownPeriodInMinutes": {
            "type": "integer",
            "description": "Cooldown Period In Minutes",
            "format": "int32",
            "example": 10
          },
          "rules": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "description": "type",
                "example": "nested"
              },
              "childrenRules": {
                "type": "object",
                "properties": {
                  "type": {
                    "type": "string",
                    "description": "type",
                    "example": "nested"
                  }
                },
                "description": "childrenRules",
                "discriminator": {
                  "propertyName": "type"
                }
              }
            },
            "description": "Configuration details of the Rules based on which the Action will be triggered",
            "example": {
              "logic": "OR",
              "args": [
                "item buy,price,integer,Sum GT 100",
                "item buy,sku,integer,Count GT 5"
              ]
            },
            "discriminator": {
              "propertyName": "type"
            },
            "$$ref": "#/components/schemas/RulesDocument"
          },
          "actionTriggers": {
            "type": "array",
            "example": [
              {
                "type": "Webhook",
                "webhookURL": "https://hooks.us.webexconnect.io/events/6M347NJ6",
                "attributes": {
                  "httpverb": "post",
                  "requestbody": "{\"SMS\":\"12263762551\",\"callID\":\"\",\"MessageToSend\":\"Hello there!\"}"
                }
              }
            ],
            "items": {
              "required": [
                "type"
              ],
              "type": "object",
              "properties": {
                "type": {
                  "type": "string",
                  "description": "Type",
                  "example": "Webhook"
                }
              },
              "$$ref": "#/components/schemas/JourneyActionTriggerConfig"
            }
          }
        },
        "description": "Journey Action Configuration Response Model",
        "$$ref": "#/components/schemas/JourneyActionConfigResponseModel"
      }
    },
    "$$ref": "#/components/schemas/JourneyActionResponse"
  }
  ```
- **`400`** — Bad Request
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "400 BAD_REQUEST",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Bad Request"
      },
      "errors": {
        "type": "array",
        "description": "Bad Request",
        "example": [
          "Id cannot be null"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError400"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

## 6. Journey: Workspace Management

### 6.1 Workspace Management: Create Workspace

**Endpoint:** `POST /admin/v1/api/workspace`

Create Workspace in JDS. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope.It requires the appropriate cjds:admin_org_write or cjp:config_write scopes

#### Request Body Schema

```json
{
  "required": [
    "description",
    "name"
  ],
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "description": "Workspace Name",
      "example": "Customer-Journey-Widget"
    },
    "description": {
      "type": "string",
      "description": "Workspace Description",
      "example": "This is for sandbox environment"
    }
  },
  "description": "Create or Update Workspace of an organization",
  "$$ref": "#/components/schemas/WorkspaceRequestModel"
}
```

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "string",
            "description": "Created Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "createdBy": {
            "type": "string",
            "description": "Created By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "updatedAt": {
            "type": "string",
            "description": "Updated Timestamp",
            "example": "2022-10-18T04:21:34.124Z"
          },
          "updatedBy": {
            "type": "string",
            "description": "Updated By",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          },
          "name": {
            "type": "string",
            "description": "Organization Name",
            "example": "Demo Assure"
          },
          "isActive": {
            "type": "boolean",
            "description": "Is An Organization Active",
            "example": true
          },
          "workspaces": {
            "type": "array",
            "description": "Workspaces",
            "items": {
              "type": "object",
              "properties": {
                "id": {
                  "type": "string",
                  "description": "Workspace ID",
                  "example": "99ab6909-f982-410d-9e2f-16971d18ae24"
                },
                "name": {
                  "type": "string",
                  "description": "Workspace Name",
                  "example": "Customer-Journey-Widget"
                },
                "description": {
                  "type": "string",
                  "description": "Workspace Description",
                  "example": "This is for sandbox1 environment"
                },
                "wxccSubscriptionIds": {
                  "type": "array",
                  "description": "List of Wxcc Subscription Ids",
                  "example": [
                    "task:new",
                    "agent:login"
                  ],
                  "items": {
                    "type": "string"
                  }
                }
              },
              "description": "Workspace under an organization",
              "$$ref": "#/components/schemas/WorkspaceResponseModel"
            }
          },
          "enabledFeatureIds": {
            "type": "array",
            "description": "Enabled Feature Ids",
            "example": [
              "63d2d13e9544747f22f391cf5"
            ],
            "items": {
              "type": "string"
            }
          },
          "settings": {
            "type": "object",
            "properties": {
              "general": {
                "type": "object",
                "properties": {
                  "dataRetentionDays": {
                    "type": "integer",
                    "description": "Data Retention Days",
                    "format": "int32",
                    "example": 365
                  }
                },
                "description": "Create Or Update Organization General Settings",
                "$$ref": "#/components/schemas/GeneralSettingsModel"
              },
              "webex": {
                "type": "object",
                "properties": {
                  "env": {
                    "type": "string",
                    "description": "Webex Environment Name",
                    "example": "qaus1"
                  }
                },
                "description": "Create Or Update Organization Webex Settings",
                "$$ref": "#/components/schemas/WebexSettingsModel"
              }
            },
            "description": "Create Or Update Organization Settings",
            "$$ref": "#/components/schemas/OrganizationSettingsModel"
          }
        },
        "description": "Organization Response Model",
        "$$ref": "#/components/schemas/OrganizationResponseModel"
      }
    },
    "$$ref": "#/components/schemas/OrganizationResponse"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 6.2 Workspace Management: Delete Workspace

**Endpoint:** `DELETE /admin/v1/api/workspace/workspace-id/{workspaceId}`

Delete Workspace By Id. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_write or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Workspace ID",
            "example": "99ab6909-f982-410d-9e2f-16971d18ae24"
          },
          "name": {
            "type": "string",
            "description": "Workspace Name",
            "example": "Customer-Journey-Widget"
          },
          "description": {
            "type": "string",
            "description": "Workspace Description",
            "example": "This is for sandbox1 environment"
          },
          "wxccSubscriptionIds": {
            "type": "array",
            "description": "List of Wxcc Subscription Ids",
            "example": [
              "task:new",
              "agent:login"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Workspace under an organization",
        "$$ref": "#/components/schemas/WorkspaceResponseModel"
      }
    },
    "$$ref": "#/components/schemas/WorkspaceResponse"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 6.3 Workspace Management: Get All Workspaces

**Endpoint:** `GET /admin/v1/api/workspace`

Get All Workspaces. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_read or cjds:admin_org_write scopes or cjp:config_read or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `filter` | `query` | `string` | No | Optional filter which can be applied to the elements to be fetched.   This parameter uses the RSQL query syntax, a URI-friendly format for expressing criteria for filtering REST entities. For more information about RSQL in general, see [this reference](https://developer.here.com/documentation/data-client-library/dev_guide/client/rsql.html). For a list of supported operators, see this [syntax guide](https://github.com/perplexhub/rsql-jpa-specification#rsql-syntax-reference). |
| `sortBy` | `query` | `string` | No | Sort By Field |
| `sort` | `query` | `string` | No | Sort direction |
| `page` | `query` | `integer` | No | Index of the page of results to be fetched.  Results are returned in blocks of pageSize elements. This parameter specifies which page number to retrieve.The page numbering starts with 0. |
| `pageSize` | `query` | `integer` | No | Number of items to be displayed on a page. |

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "array",
        "description": "Data part of the response",
        "items": {
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "description": "Workspace ID",
              "example": "99ab6909-f982-410d-9e2f-16971d18ae24"
            },
            "name": {
              "type": "string",
              "description": "Workspace Name",
              "example": "Customer-Journey-Widget"
            },
            "description": {
              "type": "string",
              "description": "Workspace Description",
              "example": "This is for sandbox1 environment"
            },
            "wxccSubscriptionIds": {
              "type": "array",
              "description": "List of Wxcc Subscription Ids",
              "example": [
                "task:new",
                "agent:login"
              ],
              "items": {
                "type": "string"
              }
            }
          },
          "description": "Workspace under an organization",
          "$$ref": "#/components/schemas/WorkspaceResponseModel"
        }
      }
    },
    "$$ref": "#/components/schemas/WorkspaceResponseList"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 6.4 Workspace Management: Get Workspace

**Endpoint:** `GET /admin/v1/api/workspace/workspace-id/{workspaceId}`

Get workspace details. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_read or cjds:admin_org_write scopes or cjp:config_read or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Workspace ID",
            "example": "99ab6909-f982-410d-9e2f-16971d18ae24"
          },
          "name": {
            "type": "string",
            "description": "Workspace Name",
            "example": "Customer-Journey-Widget"
          },
          "description": {
            "type": "string",
            "description": "Workspace Description",
            "example": "This is for sandbox1 environment"
          },
          "wxccSubscriptionIds": {
            "type": "array",
            "description": "List of Wxcc Subscription Ids",
            "example": [
              "task:new",
              "agent:login"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Workspace under an organization",
        "$$ref": "#/components/schemas/WorkspaceResponseModel"
      }
    },
    "$$ref": "#/components/schemas/WorkspaceResponse"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---

### 6.5 Workspace Management: Update Workspace

**Endpoint:** `PUT /admin/v1/api/workspace/workspace-id/{workspaceId}`

Update workspace by Id. Use the cjp scope if you have a contact center license; otherwise, use the cjds scope. It requires the appropriate cjds:admin_org_write or cjp:config_write scopes

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `workspaceId` | `path` | `string` | Yes | Workspace ID |

#### Request Body Schema

```json
{
  "required": [
    "description",
    "name"
  ],
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "description": "Workspace Name",
      "example": "Customer-Journey-Widget"
    },
    "description": {
      "type": "string",
      "description": "Workspace Description",
      "example": "This is for sandbox environment"
    }
  },
  "description": "Create or Update Workspace of an organization",
  "$$ref": "#/components/schemas/WorkspaceRequestModel"
}
```

#### Responses

- **`200`** — Ok
  ```json
  {
    "type": "object",
    "properties": {
      "meta": {
        "type": "object",
        "properties": {
          "organizationId": {
            "type": "string",
            "description": "Organization ID",
            "example": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
          }
        },
        "description": "Meta information of the response",
        "example": {
          "organizationId": "1eb65fdf-9643-417f-9974-ad72cae0e10f"
        },
        "$$ref": "#/components/schemas/BaseMetaResponseEnvelope"
      },
      "data": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Workspace ID",
            "example": "99ab6909-f982-410d-9e2f-16971d18ae24"
          },
          "name": {
            "type": "string",
            "description": "Workspace Name",
            "example": "Customer-Journey-Widget"
          },
          "description": {
            "type": "string",
            "description": "Workspace Description",
            "example": "This is for sandbox1 environment"
          },
          "wxccSubscriptionIds": {
            "type": "array",
            "description": "List of Wxcc Subscription Ids",
            "example": [
              "task:new",
              "agent:login"
            ],
            "items": {
              "type": "string"
            }
          }
        },
        "description": "Workspace under an organization",
        "$$ref": "#/components/schemas/WorkspaceResponseModel"
      }
    },
    "$$ref": "#/components/schemas/WorkspaceResponse"
  }
  ```
- **`404`** — Resource not found
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "404 NOT_FOUND",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource not found"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Found",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 Not Found"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError404"
  }
  ```
- **`409`** — Resource already exists
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "409 CONFLICT",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Resource Already Exists"
      },
      "errors": {
        "type": "array",
        "description": "Resource Already Exists",
        "example": [
          "Id 3249892348-sdfjsdhf-345hdsf-345345 already exists"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError409"
  }
  ```
- **`429`** — Too many requests
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "429 TOO_MANY_REQUESTS",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Too many requests"
      },
      "errors": {
        "type": "array",
        "description": "Too many requests",
        "example": [
          "Too many requests"
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError429"
  }
  ```
- **`500`** — Internal server error
  ```json
  {
    "required": [
      "trackingId"
    ],
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "description": "Http Status Description",
        "example": "500 INTERNAL_SERVER_ERROR",
        "enum": [
          "100 CONTINUE",
          "101 SWITCHING_PROTOCOLS",
          "102 PROCESSING",
          "103 EARLY_HINTS",
          "103 CHECKPOINT",
          "200 OK",
          "201 CREATED",
          "202 ACCEPTED",
          "203 NON_AUTHORITATIVE_INFORMATION",
          "204 NO_CONTENT",
          "205 RESET_CONTENT",
          "206 PARTIAL_CONTENT",
          "207 MULTI_STATUS",
          "208 ALREADY_REPORTED",
          "226 IM_USED",
          "300 MULTIPLE_CHOICES",
          "301 MOVED_PERMANENTLY",
          "302 FOUND",
          "302 MOVED_TEMPORARILY",
          "303 SEE_OTHER",
          "304 NOT_MODIFIED",
          "305 USE_PROXY",
          "307 TEMPORARY_REDIRECT",
          "308 PERMANENT_REDIRECT",
          "400 BAD_REQUEST",
          "401 UNAUTHORIZED",
          "402 PAYMENT_REQUIRED",
          "403 FORBIDDEN",
          "404 NOT_FOUND",
          "405 METHOD_NOT_ALLOWED",
          "406 NOT_ACCEPTABLE",
          "407 PROXY_AUTHENTICATION_REQUIRED",
          "408 REQUEST_TIMEOUT",
          "409 CONFLICT",
          "410 GONE",
          "411 LENGTH_REQUIRED",
          "412 PRECONDITION_FAILED",
          "413 PAYLOAD_TOO_LARGE",
          "413 REQUEST_ENTITY_TOO_LARGE",
          "414 URI_TOO_LONG",
          "414 REQUEST_URI_TOO_LONG",
          "415 UNSUPPORTED_MEDIA_TYPE",
          "416 REQUESTED_RANGE_NOT_SATISFIABLE",
          "417 EXPECTATION_FAILED",
          "418 I_AM_A_TEAPOT",
          "419 INSUFFICIENT_SPACE_ON_RESOURCE",
          "420 METHOD_FAILURE",
          "421 DESTINATION_LOCKED",
          "422 UNPROCESSABLE_ENTITY",
          "423 LOCKED",
          "424 FAILED_DEPENDENCY",
          "425 TOO_EARLY",
          "426 UPGRADE_REQUIRED",
          "428 PRECONDITION_REQUIRED",
          "429 TOO_MANY_REQUESTS",
          "431 REQUEST_HEADER_FIELDS_TOO_LARGE",
          "451 UNAVAILABLE_FOR_LEGAL_REASONS",
          "500 INTERNAL_SERVER_ERROR",
          "501 NOT_IMPLEMENTED",
          "502 BAD_GATEWAY",
          "503 SERVICE_UNAVAILABLE",
          "504 GATEWAY_TIMEOUT",
          "505 HTTP_VERSION_NOT_SUPPORTED",
          "506 VARIANT_ALSO_NEGOTIATES",
          "507 INSUFFICIENT_STORAGE",
          "508 LOOP_DETECTED",
          "509 BANDWIDTH_LIMIT_EXCEEDED",
          "510 NOT_EXTENDED",
          "511 NETWORK_AUTHENTICATION_REQUIRED"
        ]
      },
      "message": {
        "type": "string",
        "description": "Error Message",
        "example": "Internal server error"
      },
      "errors": {
        "type": "array",
        "description": "Internal server error",
        "example": [
          "Internal server error "
        ],
        "items": {
          "type": "string"
        }
      },
      "timestamp": {
        "type": "string",
        "description": "Occurred timestamp",
        "format": "date-time",
        "example": "2023-03-27T20:59:32.376Z"
      },
      "trackingId": {
        "type": "string",
        "description": "Unique ID by which a request can be debugged. Please provide if opening a support case.",
        "example": "76cd71d0e678a8bb"
      }
    },
    "$$ref": "#/components/schemas/ApiError500"
  }
  ```

---
