# Webex Contact Center: Flow Orchestration Documentation & Schema Reference

This document is an automated structured reference of all API endpoints under **Webex Contact Center: Flow Orchestration**, including OpenAPI specifications, HTTP methods, paths, parameters, request body schemas, and response schemas.

## Table of Contents

- [1. Flow Orchestration: Custom Functions](#1-flow-orchestration--custom-functions)
- [2. Flow Orchestration: Flow Activities](#2-flow-orchestration--flow-activities)
- [3. Flow Orchestration: Flow Event Specifications](#3-flow-orchestration--flow-event-specifications)
- [4. Flow Orchestration: Flow Templates](#4-flow-orchestration--flow-templates)
- [5. Flow Orchestration: Flows](#5-flow-orchestration--flows)
- [6. Flow Orchestration: Legacy Flows](#6-flow-orchestration--legacy-flows)

---

## 1. Flow Orchestration: Custom Functions

### 1.1 Custom Functions: Create a Custom Function

**Endpoint:** `POST /v1/{orgId}/functions`

Create a new custom function. The source code is provided as an escaped string and the runtime defaults to the highest supported runtime for the given language.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |

#### Request Body Schema

```json
{
  "title": "FnCreateReq",
  "type": "object",
  "description": "Source code and metadata of a custom function. `language` defaults to `js`. `selectedRuntime` defaults to the highest supported runtime for the chosen language. The `outputs` field is a stringified (escaped) JSON of output variable names mapped to sample values.",
  "additionalProperties": true,
  "properties": {
    "name": {
      "type": "string",
      "description": "Function name. Must be unique within the organization.",
      "example": "validateZipCode"
    },
    "description": {
      "type": "string",
      "description": "Human-readable description of the function.",
      "example": "Returns true if the supplied US zip code is in a valid 5-digit format."
    },
    "language": {
      "type": "string",
      "description": "Programming language. Defaults to `js`. Valid values are 'js', 'py'",
      "enum": [
        "js",
        "py"
      ],
      "default": "js",
      "example": "js"
    },
    "selectedRuntime": {
      "type": "string",
      "description": "Runtime identifier (case-sensitive). For example, `nodejs22.x` or `python3.13`. Defaults to the highest supported runtime for the chosen language.",
      "example": "nodejs22.x"
    },
    "timeoutInSec": {
      "type": "integer",
      "format": "int32",
      "description": "Maximum execution time for the function, in seconds.",
      "example": 3
    },
    "sourceCode": {
      "type": "string",
      "description": "Function source code as an escaped string. The handler must be an exported async function `export const handle = async (request, response) => { ... }`. Read inputs from `request.inputs.*`, set the result via `response.data = { ... }`, and `return response`.",
      "example": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n"
    },
    "inputs": {
      "type": "array",
      "description": "Declared inputs of the function.",
      "items": {
        "title": "FnInputDef",
        "type": "object",
        "description": "A declared input variable of a custom function.",
        "additionalProperties": true,
        "properties": {
          "name": {
            "type": "string",
            "description": "Input variable name.",
            "example": "zip"
          },
          "dataType": {
            "type": "string",
            "description": "Input data type. Valid values are 'boolean', 'datetime', 'decimal', 'integer', 'json', 'string'",
            "enum": [
              "boolean",
              "datetime",
              "decimal",
              "integer",
              "json",
              "string"
            ],
            "example": "string"
          },
          "value": {
            "description": "Default or sample value for the input.",
            "example": "94043"
          }
        },
        "$$ref": "#/components/schemas/FnInputDef"
      }
    },
    "outputs": {
      "type": "string",
      "description": "Stringified JSON of output variable names mapped to sample values.",
      "example": "{\"isValid\":true}"
    }
  },
  "example": {
    "name": "validateZipCode",
    "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
    "language": "js",
    "selectedRuntime": "nodejs22.x",
    "timeoutInSec": 3,
    "sourceCode": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n",
    "inputs": [
      {
        "name": "zip",
        "dataType": "string",
        "value": "94043"
      }
    ],
    "outputs": "{\"isValid\":true}"
  },
  "$$ref": "#/components/schemas/FnCreateReq"
}
```

#### Responses

- **`201`** — Custom function created successfully.
  ```json
  {
    "title": "FnDataResp",
    "type": "object",
    "description": "A single custom function. The source code is returned under `fnCode`, and all lifecycle metadata under `fnMetadata`.",
    "additionalProperties": true,
    "properties": {
      "fnCode": {
        "type": "string",
        "description": "Function source code as an escaped string. The handler is an exported async function `export const handle = async (request, response) => { ... }`.",
        "example": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n"
      },
      "fnMetadata": {
        "title": "FnMetadata",
        "type": "object",
        "description": "Metadata for a custom function (no source code). Returned in list responses and inside the `fnMetadata` envelope of a single-function response.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Function ID. Hexadecimal ObjectId.",
            "example": "64f1b2c3d4e5f6a7b8c9d0e1"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID that owns the function.",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "name": {
            "type": "string",
            "description": "Function name.",
            "example": "validateZipCode"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the function.",
            "example": "Returns true if the supplied US zip code is in a valid 5-digit format."
          },
          "language": {
            "type": "string",
            "description": "Programming language.",
            "enum": [
              "js",
              "py"
            ],
            "example": "js"
          },
          "selectedRuntime": {
            "type": "string",
            "description": "Runtime identifier.",
            "example": "nodejs22.x"
          },
          "status": {
            "type": "string",
            "description": "Lifecycle status.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Published"
          },
          "timeoutInSec": {
            "type": "integer",
            "format": "int32",
            "description": "Maximum execution time for the function, in seconds.",
            "example": 3
          },
          "tagVersionMap": {
            "type": "object",
            "description": "Map of publish tag to the function version it currently points to.",
            "additionalProperties": true,
            "example": {
              "Dev": "1",
              "Latest": "1"
            }
          },
          "lockedBy": {
            "type": "string",
            "description": "User ID currently holding the edit lock, or empty if unlocked.",
            "example": ""
          },
          "createdBy": {
            "type": "string",
            "description": "User ID that created the function.",
            "example": "user@example.com"
          },
          "createdDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the function was created.",
            "example": "2026-05-28T14:23:01Z"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "User ID that last modified the function.",
            "example": "user@example.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp of the most recent modification.",
            "example": "2026-05-28T14:23:01Z"
          }
        },
        "example": {
          "id": "64f1b2c3d4e5f6a7b8c9d0e1",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "name": "validateZipCode",
          "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
          "language": "js",
          "selectedRuntime": "nodejs22.x",
          "status": "Published",
          "timeoutInSec": 3,
          "tagVersionMap": {
            "Dev": "1",
            "Latest": "1"
          },
          "lockedBy": "",
          "createdBy": "user@example.com",
          "createdDate": "2026-05-28T14:23:01Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-28T14:23:01Z"
        },
        "$$ref": "#/components/schemas/FnMetadata"
      }
    },
    "example": {
      "fnCode": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n",
      "fnMetadata": {
        "id": "64f1b2c3d4e5f6a7b8c9d0e1",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "name": "validateZipCode",
        "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
        "language": "js",
        "selectedRuntime": "nodejs22.x",
        "status": "Published",
        "timeoutInSec": 3,
        "tagVersionMap": {
          "Dev": "1",
          "Latest": "1"
        },
        "lockedBy": "",
        "createdBy": "user@example.com",
        "createdDate": "2026-05-28T14:23:01Z",
        "lastModifiedBy": "user@example.com",
        "lastModifiedDate": "2026-05-28T14:23:01Z"
      }
    },
    "$$ref": "#/components/schemas/FnDataResp"
  }
  ```
- **`400`** — Bad Request. Causes include: function body missing or malformed payload.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`409`** — Conflict. A function with the same name already exists in the org.
  ```json
  {
    "title": "FnConflictResponse",
    "type": "object",
    "description": "Conflict envelope returned when a function with the same name already exists in the org.",
    "additionalProperties": true,
    "properties": {
      "status": {
        "type": "integer",
        "description": "HTTP status code.",
        "example": 409
      },
      "errors": {
        "type": "array",
        "description": "The conflicts encountered.",
        "items": {
          "type": "object",
          "additionalProperties": true,
          "properties": {
            "description": {
              "type": "string",
              "description": "Human-readable description of the conflict.",
              "example": "409 CONFLICT \"Function with name: validateZipCode already exists in org: 8eb7da9a-c81c-4d13-b08b-38fdeb7330d8. Please choose a different name.\""
            },
            "type": {
              "type": "string",
              "description": "Error type.",
              "example": "Conflict"
            }
          }
        }
      }
    },
    "example": {
      "status": 409,
      "errors": [
        {
          "description": "409 CONFLICT \"Function with name: validateZipCode already exists in org: 8eb7da9a-c81c-4d13-b08b-38fdeb7330d8. Please choose a different name.\"",
          "type": "Conflict"
        }
      ]
    },
    "$$ref": "#/components/schemas/FnConflictResponse"
  }
  ```
- **`500`** — Internal Server Error.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.2 Custom Functions: Delete a Custom Function

**Endpoint:** `DELETE /v1/{orgId}/functions/{id}`

Delete a custom function by ID. Use `isForceDeletion=true` to delete even when the function is referenced by one or more flows.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `id` | `path` | `string` | Yes | Custom function ID. |
| `isForceDeletion` | `query` | `boolean` | No | If `true`, deletes the function regardless of its usage in flows. |

#### Responses

- **`204`** — Custom function deleted successfully.
- **`400`** — Bad Request.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`404`** — No function found for the supplied ID.
- **`500`** — Internal Server Error.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.3 Custom Functions: Export a Custom Function

**Endpoint:** `POST /v1/{orgId}/functions/{id}:export`

Export a custom function for the given version or publish tag. Returns the plain function-definition JSON (name, language, runtime, description, source code, inputs, and outputs), suitable for re-importing via the import API.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `id` | `path` | `string` | Yes | Custom function ID. |
| `versionOrTag` | `query` | `string` | No | Version number or publish tag of the source code to export. If omitted, the latest published version is exported. |

#### Responses

- **`200`** — Export succeeded.
  ```json
  {
    "title": "FnExport",
    "type": "object",
    "description": "Exported function definition, suitable for re-importing via the import API as an uploaded JSON file.",
    "additionalProperties": true,
    "properties": {
      "name": {
        "type": "string",
        "description": "Function name.",
        "example": "validateZipCode"
      },
      "language": {
        "type": "string",
        "description": "Source language of the function (for example, `js`, `py`).",
        "example": "js"
      },
      "runtime": {
        "type": "string",
        "description": "Runtime the function executes on.",
        "example": "nodejs22.x"
      },
      "description": {
        "type": "string",
        "description": "Human-readable description of the function.",
        "example": "Validates and normalizes a US ZIP code."
      },
      "sourceCode": {
        "type": "string",
        "description": "Full function source code.",
        "example": "export const handle = (request, response) => { /* ... */ };"
      },
      "inputs": {
        "type": "array",
        "description": "Declared function inputs.",
        "items": {
          "type": "object",
          "additionalProperties": true
        }
      },
      "outputs": {
        "type": "string",
        "description": "Declared function outputs as a JSON-encoded string.",
        "example": "{\"myOutputVar1\": 7, \"myOutputVar2\": \"String data\"}"
      }
    },
    "example": {
      "name": "validateZipCode",
      "language": "js",
      "runtime": "nodejs22.x",
      "description": "Validates and normalizes a US ZIP code.",
      "sourceCode": "export const handle = (request, response) => { /* ... */ };",
      "inputs": [],
      "outputs": "{\"myOutputVar1\": 7, \"myOutputVar2\": \"String data\"}"
    },
    "$$ref": "#/components/schemas/FnExport"
  }
  ```
- **`400`** — Bad Request. The function ID has an invalid format.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`500`** — Export failed.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.4 Custom Functions: Get a Custom Function

**Endpoint:** `GET /v1/{orgId}/functions/{id}`

Retrieve a custom function by its ID. Use `versionOrTag` to fetch a specific published version, or omit it to get the draft.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `id` | `path` | `string` | Yes | Custom function ID. Hexadecimal ObjectId returned by the create or list APIs. |
| `versionOrTag` | `query` | `string` | No | Version number or publish tag of the source code to return (for example, `Dev`, `Live`, or `2`). If omitted, the draft version is returned. |
| `metaDataOnly` | `query` | `string` | No | If `true`, returns only metadata and excludes source code. If `false` or omitted, returns both metadata and source code. |

#### Responses

- **`200`** — Custom function retrieved successfully.
  ```json
  {
    "title": "FnDataResp",
    "type": "object",
    "description": "A single custom function. The source code is returned under `fnCode`, and all lifecycle metadata under `fnMetadata`.",
    "additionalProperties": true,
    "properties": {
      "fnCode": {
        "type": "string",
        "description": "Function source code as an escaped string. The handler is an exported async function `export const handle = async (request, response) => { ... }`.",
        "example": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n"
      },
      "fnMetadata": {
        "title": "FnMetadata",
        "type": "object",
        "description": "Metadata for a custom function (no source code). Returned in list responses and inside the `fnMetadata` envelope of a single-function response.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Function ID. Hexadecimal ObjectId.",
            "example": "64f1b2c3d4e5f6a7b8c9d0e1"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID that owns the function.",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "name": {
            "type": "string",
            "description": "Function name.",
            "example": "validateZipCode"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the function.",
            "example": "Returns true if the supplied US zip code is in a valid 5-digit format."
          },
          "language": {
            "type": "string",
            "description": "Programming language.",
            "enum": [
              "js",
              "py"
            ],
            "example": "js"
          },
          "selectedRuntime": {
            "type": "string",
            "description": "Runtime identifier.",
            "example": "nodejs22.x"
          },
          "status": {
            "type": "string",
            "description": "Lifecycle status.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Published"
          },
          "timeoutInSec": {
            "type": "integer",
            "format": "int32",
            "description": "Maximum execution time for the function, in seconds.",
            "example": 3
          },
          "tagVersionMap": {
            "type": "object",
            "description": "Map of publish tag to the function version it currently points to.",
            "additionalProperties": true,
            "example": {
              "Dev": "1",
              "Latest": "1"
            }
          },
          "lockedBy": {
            "type": "string",
            "description": "User ID currently holding the edit lock, or empty if unlocked.",
            "example": ""
          },
          "createdBy": {
            "type": "string",
            "description": "User ID that created the function.",
            "example": "user@example.com"
          },
          "createdDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the function was created.",
            "example": "2026-05-28T14:23:01Z"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "User ID that last modified the function.",
            "example": "user@example.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp of the most recent modification.",
            "example": "2026-05-28T14:23:01Z"
          }
        },
        "example": {
          "id": "64f1b2c3d4e5f6a7b8c9d0e1",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "name": "validateZipCode",
          "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
          "language": "js",
          "selectedRuntime": "nodejs22.x",
          "status": "Published",
          "timeoutInSec": 3,
          "tagVersionMap": {
            "Dev": "1",
            "Latest": "1"
          },
          "lockedBy": "",
          "createdBy": "user@example.com",
          "createdDate": "2026-05-28T14:23:01Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-28T14:23:01Z"
        },
        "$$ref": "#/components/schemas/FnMetadata"
      }
    },
    "example": {
      "fnCode": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n",
      "fnMetadata": {
        "id": "64f1b2c3d4e5f6a7b8c9d0e1",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "name": "validateZipCode",
        "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
        "language": "js",
        "selectedRuntime": "nodejs22.x",
        "status": "Published",
        "timeoutInSec": 3,
        "tagVersionMap": {
          "Dev": "1",
          "Latest": "1"
        },
        "lockedBy": "",
        "createdBy": "user@example.com",
        "createdDate": "2026-05-28T14:23:01Z",
        "lastModifiedBy": "user@example.com",
        "lastModifiedDate": "2026-05-28T14:23:01Z"
      }
    },
    "$$ref": "#/components/schemas/FnDataResp"
  }
  ```
- **`400`** — Bad Request. A required parameter was missing or had an invalid format.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`404`** — No function found for the supplied ID.
- **`500`** — Internal Server Error.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.5 Custom Functions: Import a Custom Function

**Endpoint:** `POST /v1/{orgId}/functions:import`

Import a custom function from a previously exported function-definition JSON file, uploaded as the multipart `file` part (not a zip or base64 envelope). Use `overwrite=true` to replace any existing function with the same name.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `overwrite` | `query` | `boolean` | No | If `true`, overwrites a function with the same name if one already exists. |
| `associatedRcs` | `query` | `array` | No | Optional list of associated routing-context IDs. |

#### Request Body Schema

```json
{
  "type": "object",
  "properties": {
    "file": {
      "type": "string",
      "format": "binary",
      "description": "Function-definition JSON document produced by the export API, uploaded as the multipart file part (not a zip or base64 envelope)."
    }
  },
  "required": [
    "file"
  ]
}
```

#### Responses

- **`201`** — Custom function imported successfully.
  ```json
  {
    "title": "FnDataResp",
    "type": "object",
    "description": "A single custom function. The source code is returned under `fnCode`, and all lifecycle metadata under `fnMetadata`.",
    "additionalProperties": true,
    "properties": {
      "fnCode": {
        "type": "string",
        "description": "Function source code as an escaped string. The handler is an exported async function `export const handle = async (request, response) => { ... }`.",
        "example": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n"
      },
      "fnMetadata": {
        "title": "FnMetadata",
        "type": "object",
        "description": "Metadata for a custom function (no source code). Returned in list responses and inside the `fnMetadata` envelope of a single-function response.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Function ID. Hexadecimal ObjectId.",
            "example": "64f1b2c3d4e5f6a7b8c9d0e1"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID that owns the function.",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "name": {
            "type": "string",
            "description": "Function name.",
            "example": "validateZipCode"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the function.",
            "example": "Returns true if the supplied US zip code is in a valid 5-digit format."
          },
          "language": {
            "type": "string",
            "description": "Programming language.",
            "enum": [
              "js",
              "py"
            ],
            "example": "js"
          },
          "selectedRuntime": {
            "type": "string",
            "description": "Runtime identifier.",
            "example": "nodejs22.x"
          },
          "status": {
            "type": "string",
            "description": "Lifecycle status.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Published"
          },
          "timeoutInSec": {
            "type": "integer",
            "format": "int32",
            "description": "Maximum execution time for the function, in seconds.",
            "example": 3
          },
          "tagVersionMap": {
            "type": "object",
            "description": "Map of publish tag to the function version it currently points to.",
            "additionalProperties": true,
            "example": {
              "Dev": "1",
              "Latest": "1"
            }
          },
          "lockedBy": {
            "type": "string",
            "description": "User ID currently holding the edit lock, or empty if unlocked.",
            "example": ""
          },
          "createdBy": {
            "type": "string",
            "description": "User ID that created the function.",
            "example": "user@example.com"
          },
          "createdDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the function was created.",
            "example": "2026-05-28T14:23:01Z"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "User ID that last modified the function.",
            "example": "user@example.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp of the most recent modification.",
            "example": "2026-05-28T14:23:01Z"
          }
        },
        "example": {
          "id": "64f1b2c3d4e5f6a7b8c9d0e1",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "name": "validateZipCode",
          "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
          "language": "js",
          "selectedRuntime": "nodejs22.x",
          "status": "Published",
          "timeoutInSec": 3,
          "tagVersionMap": {
            "Dev": "1",
            "Latest": "1"
          },
          "lockedBy": "",
          "createdBy": "user@example.com",
          "createdDate": "2026-05-28T14:23:01Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-28T14:23:01Z"
        },
        "$$ref": "#/components/schemas/FnMetadata"
      }
    },
    "example": {
      "fnCode": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n",
      "fnMetadata": {
        "id": "64f1b2c3d4e5f6a7b8c9d0e1",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "name": "validateZipCode",
        "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
        "language": "js",
        "selectedRuntime": "nodejs22.x",
        "status": "Published",
        "timeoutInSec": 3,
        "tagVersionMap": {
          "Dev": "1",
          "Latest": "1"
        },
        "lockedBy": "",
        "createdBy": "user@example.com",
        "createdDate": "2026-05-28T14:23:01Z",
        "lastModifiedBy": "user@example.com",
        "lastModifiedDate": "2026-05-28T14:23:01Z"
      }
    },
    "$$ref": "#/components/schemas/FnDataResp"
  }
  ```
- **`400`** — Bad Request. The supplied function-definition file is corrupted or malformed.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`500`** — Internal Server Error.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.6 Custom Functions: List Custom Functions

**Endpoint:** `GET /v1/{orgId}/functions`

List or search custom functions in the organization. Without filters, returns all custom functions. Supports filtering by name, language, and status, plus sorting and pagination.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `isPartialMatch` | `query` | `boolean` | No | Whether to search with partial matches. If `false`, search/filter is based on exact match. |
| `isCaseSensitive` | `query` | `boolean` | No | Whether the search should be case-sensitive. Currently applicable only to the `name` field. |
| `name` | `query` | `string` | No | Filter by function name. |
| `language` | `query` | `string` | No | Filter by programming language. |
| `status` | `query` | `string` | No | Filter by one or more function statuses (comma-separated, no spaces). Case-sensitive. |
| `sortBy` | `query` | `string` | No | Comma-separated fields with order. Supported fields (case-sensitive): `name`, `language`, `status`, `lastModifiedDate`. Prefix a field with `-` for descending order; no prefix means ascending. |
| `page` | `query` | `integer` | No | Zero-based page number for the paginated query. |
| `size` | `query` | `integer` | No | Number of results per page. |
| `ids` | `query` | `string` | No | Comma-separated list of function IDs to fetch. |
| `fields` | `query` | `string` | No | Comma-separated list of function fields to include in the response. |
| `isValidation` | `query` | `boolean` | No | Used by the Tenant Management team to validate the existence of functions with given IDs regardless of the user's RBAC access. |

#### Responses

- **`200`** — Custom functions retrieved successfully.
  ```json
  {
    "title": "FnListResponse",
    "type": "object",
    "description": "Paginated list of custom functions. Function metadata records are returned under `data`, with pagination details under `pageInfo`.",
    "additionalProperties": true,
    "properties": {
      "data": {
        "type": "array",
        "description": "Page of custom function metadata records. Each entry carries metadata only; the source code is returned only when fetching a single function.",
        "items": {
          "title": "FnMetadata",
          "type": "object",
          "description": "Metadata for a custom function (no source code). Returned in list responses and inside the `fnMetadata` envelope of a single-function response.",
          "additionalProperties": true,
          "properties": {
            "id": {
              "type": "string",
              "description": "Function ID. Hexadecimal ObjectId.",
              "example": "64f1b2c3d4e5f6a7b8c9d0e1"
            },
            "orgId": {
              "type": "string",
              "description": "Organization ID that owns the function.",
              "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
            },
            "name": {
              "type": "string",
              "description": "Function name.",
              "example": "validateZipCode"
            },
            "description": {
              "type": "string",
              "description": "Human-readable description of the function.",
              "example": "Returns true if the supplied US zip code is in a valid 5-digit format."
            },
            "language": {
              "type": "string",
              "description": "Programming language.",
              "enum": [
                "js",
                "py"
              ],
              "example": "js"
            },
            "selectedRuntime": {
              "type": "string",
              "description": "Runtime identifier.",
              "example": "nodejs22.x"
            },
            "status": {
              "type": "string",
              "description": "Lifecycle status.",
              "enum": [
                "Draft",
                "Published"
              ],
              "example": "Published"
            },
            "timeoutInSec": {
              "type": "integer",
              "format": "int32",
              "description": "Maximum execution time for the function, in seconds.",
              "example": 3
            },
            "tagVersionMap": {
              "type": "object",
              "description": "Map of publish tag to the function version it currently points to.",
              "additionalProperties": true,
              "example": {
                "Dev": "1",
                "Latest": "1"
              }
            },
            "lockedBy": {
              "type": "string",
              "description": "User ID currently holding the edit lock, or empty if unlocked.",
              "example": ""
            },
            "createdBy": {
              "type": "string",
              "description": "User ID that created the function.",
              "example": "user@example.com"
            },
            "createdDate": {
              "type": "string",
              "format": "date-time",
              "description": "Timestamp the function was created.",
              "example": "2026-05-28T14:23:01Z"
            },
            "lastModifiedBy": {
              "type": "string",
              "description": "User ID that last modified the function.",
              "example": "user@example.com"
            },
            "lastModifiedDate": {
              "type": "string",
              "format": "date-time",
              "description": "Timestamp of the most recent modification.",
              "example": "2026-05-28T14:23:01Z"
            }
          },
          "example": {
            "id": "64f1b2c3d4e5f6a7b8c9d0e1",
            "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
            "name": "validateZipCode",
            "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
            "language": "js",
            "selectedRuntime": "nodejs22.x",
            "status": "Published",
            "timeoutInSec": 3,
            "tagVersionMap": {
              "Dev": "1",
              "Latest": "1"
            },
            "lockedBy": "",
            "createdBy": "user@example.com",
            "createdDate": "2026-05-28T14:23:01Z",
            "lastModifiedBy": "user@example.com",
            "lastModifiedDate": "2026-05-28T14:23:01Z"
          },
          "$$ref": "#/components/schemas/FnMetadata"
        }
      },
      "pageInfo": {
        "title": "PageInfo",
        "type": "object",
        "description": "Pagination details for a paged list response.",
        "additionalProperties": true,
        "properties": {
          "currentPage": {
            "type": "integer",
            "format": "int32",
            "description": "Zero-based index of the returned page.",
            "example": 0
          },
          "pageSize": {
            "type": "integer",
            "format": "int32",
            "description": "Page size used by the query.",
            "example": 100
          },
          "totalPages": {
            "type": "integer",
            "format": "int32",
            "description": "Total number of pages.",
            "example": 1
          },
          "totalRecords": {
            "type": "integer",
            "format": "int64",
            "description": "Total number of records matching the query, across all pages.",
            "example": 42
          }
        },
        "example": {
          "currentPage": 0,
          "pageSize": 100,
          "totalPages": 1,
          "totalRecords": 42
        },
        "$$ref": "#/components/schemas/PageInfo"
      }
    },
    "example": {
      "data": [
        {
          "id": "64f1b2c3d4e5f6a7b8c9d0e1",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "name": "validateZipCode",
          "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
          "language": "js",
          "selectedRuntime": "nodejs22.x",
          "status": "Published",
          "timeoutInSec": 3,
          "tagVersionMap": {
            "Dev": "1",
            "Latest": "1"
          },
          "createdBy": "user@example.com",
          "createdDate": "2026-05-28T14:23:01Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-28T14:23:01Z"
        }
      ],
      "pageInfo": {
        "currentPage": 0,
        "pageSize": 100,
        "totalPages": 1,
        "totalRecords": 1
      }
    },
    "$$ref": "#/components/schemas/FnListResponse"
  }
  ```
- **`400`** — Bad Request. A required parameter was missing or had an invalid format.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`404`** — No records found matching the supplied filters.
- **`500`** — Internal Server Error.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.7 Custom Functions: Lock a Custom Function

**Endpoint:** `POST /v1/{orgId}/functions/{id}:lock`

Acquire an edit lock on a custom function to prevent concurrent writes by other users.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `id` | `path` | `string` | Yes | Custom function ID. |

#### Responses

- **`200`** — Custom function locked successfully.
  ```json
  {
    "title": "FnStatusResponse",
    "type": "string",
    "description": "Acknowledgement returned by lock/unlock operations. Returns the literal JSON string \"OK\" on success.",
    "example": "OK",
    "$$ref": "#/components/schemas/FnStatusResponse"
  }
  ```
- **`400`** — Bad Request.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`404`** — No function found for the supplied ID.
- **`500`** — Internal Server Error.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.8 Custom Functions: Publish a Custom Function

**Endpoint:** `POST /v1/{orgId}/functions/{id}:publish`

Publish the latest draft of a custom function under one or more tags (`Dev`, `Test`, `Latest`, `Live`). Ensure the function has been created or updated before calling this API.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `id` | `path` | `string` | Yes | Custom function ID. |

#### Request Body Schema

```json
{
  "title": "FnPublishReq",
  "type": "object",
  "description": "Tags and comments for a publish operation. Tags are case-sensitive.",
  "additionalProperties": true,
  "properties": {
    "tags": {
      "type": "array",
      "description": "Publish tags to apply to this version.",
      "items": {
        "type": "string",
        "enum": [
          "Dev",
          "Test",
          "Latest",
          "Live"
        ]
      },
      "example": [
        "Dev",
        "Latest"
      ]
    },
    "comment": {
      "type": "string",
      "description": "Optional publish comment.",
      "example": "Initial release."
    }
  },
  "$$ref": "#/components/schemas/FnPublishReq"
}
```

#### Responses

- **`200`** — Custom function published successfully.
  ```json
  {
    "title": "FnDataResp",
    "type": "object",
    "description": "A single custom function. The source code is returned under `fnCode`, and all lifecycle metadata under `fnMetadata`.",
    "additionalProperties": true,
    "properties": {
      "fnCode": {
        "type": "string",
        "description": "Function source code as an escaped string. The handler is an exported async function `export const handle = async (request, response) => { ... }`.",
        "example": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n"
      },
      "fnMetadata": {
        "title": "FnMetadata",
        "type": "object",
        "description": "Metadata for a custom function (no source code). Returned in list responses and inside the `fnMetadata` envelope of a single-function response.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Function ID. Hexadecimal ObjectId.",
            "example": "64f1b2c3d4e5f6a7b8c9d0e1"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID that owns the function.",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "name": {
            "type": "string",
            "description": "Function name.",
            "example": "validateZipCode"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the function.",
            "example": "Returns true if the supplied US zip code is in a valid 5-digit format."
          },
          "language": {
            "type": "string",
            "description": "Programming language.",
            "enum": [
              "js",
              "py"
            ],
            "example": "js"
          },
          "selectedRuntime": {
            "type": "string",
            "description": "Runtime identifier.",
            "example": "nodejs22.x"
          },
          "status": {
            "type": "string",
            "description": "Lifecycle status.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Published"
          },
          "timeoutInSec": {
            "type": "integer",
            "format": "int32",
            "description": "Maximum execution time for the function, in seconds.",
            "example": 3
          },
          "tagVersionMap": {
            "type": "object",
            "description": "Map of publish tag to the function version it currently points to.",
            "additionalProperties": true,
            "example": {
              "Dev": "1",
              "Latest": "1"
            }
          },
          "lockedBy": {
            "type": "string",
            "description": "User ID currently holding the edit lock, or empty if unlocked.",
            "example": ""
          },
          "createdBy": {
            "type": "string",
            "description": "User ID that created the function.",
            "example": "user@example.com"
          },
          "createdDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the function was created.",
            "example": "2026-05-28T14:23:01Z"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "User ID that last modified the function.",
            "example": "user@example.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp of the most recent modification.",
            "example": "2026-05-28T14:23:01Z"
          }
        },
        "example": {
          "id": "64f1b2c3d4e5f6a7b8c9d0e1",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "name": "validateZipCode",
          "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
          "language": "js",
          "selectedRuntime": "nodejs22.x",
          "status": "Published",
          "timeoutInSec": 3,
          "tagVersionMap": {
            "Dev": "1",
            "Latest": "1"
          },
          "lockedBy": "",
          "createdBy": "user@example.com",
          "createdDate": "2026-05-28T14:23:01Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-28T14:23:01Z"
        },
        "$$ref": "#/components/schemas/FnMetadata"
      }
    },
    "example": {
      "fnCode": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n",
      "fnMetadata": {
        "id": "64f1b2c3d4e5f6a7b8c9d0e1",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "name": "validateZipCode",
        "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
        "language": "js",
        "selectedRuntime": "nodejs22.x",
        "status": "Published",
        "timeoutInSec": 3,
        "tagVersionMap": {
          "Dev": "1",
          "Latest": "1"
        },
        "lockedBy": "",
        "createdBy": "user@example.com",
        "createdDate": "2026-05-28T14:23:01Z",
        "lastModifiedBy": "user@example.com",
        "lastModifiedDate": "2026-05-28T14:23:01Z"
      }
    },
    "$$ref": "#/components/schemas/FnDataResp"
  }
  ```
- **`400`** — Bad Request. The function ID is missing or has an invalid format.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`500`** — Publish failed.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.9 Custom Functions: Unlock a Custom Function

**Endpoint:** `POST /v1/{orgId}/functions/{id}:unlock`

Release the edit lock on a custom function so that other users can edit it.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `id` | `path` | `string` | Yes | Custom function ID. |

#### Responses

- **`200`** — Custom function unlocked successfully.
  ```json
  {
    "title": "FnStatusResponse",
    "type": "string",
    "description": "Acknowledgement returned by lock/unlock operations. Returns the literal JSON string \"OK\" on success.",
    "example": "OK",
    "$$ref": "#/components/schemas/FnStatusResponse"
  }
  ```
- **`400`** — Bad Request.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`404`** — No function found for the supplied ID.
- **`500`** — Internal Server Error.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

### 1.10 Custom Functions: Update a Custom Function

**Endpoint:** `PUT /v1/{orgId}/functions/{id}`

Update an existing custom function by ID. Replaces the draft source code and metadata with the supplied body.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `id` | `path` | `string` | Yes | Custom function ID. |

#### Request Body Schema

```json
{
  "title": "FnCreateReq",
  "type": "object",
  "description": "Source code and metadata of a custom function. `language` defaults to `js`. `selectedRuntime` defaults to the highest supported runtime for the chosen language. The `outputs` field is a stringified (escaped) JSON of output variable names mapped to sample values.",
  "additionalProperties": true,
  "properties": {
    "name": {
      "type": "string",
      "description": "Function name. Must be unique within the organization.",
      "example": "validateZipCode"
    },
    "description": {
      "type": "string",
      "description": "Human-readable description of the function.",
      "example": "Returns true if the supplied US zip code is in a valid 5-digit format."
    },
    "language": {
      "type": "string",
      "description": "Programming language. Defaults to `js`. Valid values are 'js', 'py'",
      "enum": [
        "js",
        "py"
      ],
      "default": "js",
      "example": "js"
    },
    "selectedRuntime": {
      "type": "string",
      "description": "Runtime identifier (case-sensitive). For example, `nodejs22.x` or `python3.13`. Defaults to the highest supported runtime for the chosen language.",
      "example": "nodejs22.x"
    },
    "timeoutInSec": {
      "type": "integer",
      "format": "int32",
      "description": "Maximum execution time for the function, in seconds.",
      "example": 3
    },
    "sourceCode": {
      "type": "string",
      "description": "Function source code as an escaped string. The handler must be an exported async function `export const handle = async (request, response) => { ... }`. Read inputs from `request.inputs.*`, set the result via `response.data = { ... }`, and `return response`.",
      "example": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n"
    },
    "inputs": {
      "type": "array",
      "description": "Declared inputs of the function.",
      "items": {
        "title": "FnInputDef",
        "type": "object",
        "description": "A declared input variable of a custom function.",
        "additionalProperties": true,
        "properties": {
          "name": {
            "type": "string",
            "description": "Input variable name.",
            "example": "zip"
          },
          "dataType": {
            "type": "string",
            "description": "Input data type. Valid values are 'boolean', 'datetime', 'decimal', 'integer', 'json', 'string'",
            "enum": [
              "boolean",
              "datetime",
              "decimal",
              "integer",
              "json",
              "string"
            ],
            "example": "string"
          },
          "value": {
            "description": "Default or sample value for the input.",
            "example": "94043"
          }
        },
        "$$ref": "#/components/schemas/FnInputDef"
      }
    },
    "outputs": {
      "type": "string",
      "description": "Stringified JSON of output variable names mapped to sample values.",
      "example": "{\"isValid\":true}"
    }
  },
  "example": {
    "name": "validateZipCode",
    "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
    "language": "js",
    "selectedRuntime": "nodejs22.x",
    "timeoutInSec": 3,
    "sourceCode": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n",
    "inputs": [
      {
        "name": "zip",
        "dataType": "string",
        "value": "94043"
      }
    ],
    "outputs": "{\"isValid\":true}"
  },
  "$$ref": "#/components/schemas/FnCreateReq"
}
```

#### Responses

- **`200`** — Custom function updated successfully.
  ```json
  {
    "title": "FnDataResp",
    "type": "object",
    "description": "A single custom function. The source code is returned under `fnCode`, and all lifecycle metadata under `fnMetadata`.",
    "additionalProperties": true,
    "properties": {
      "fnCode": {
        "type": "string",
        "description": "Function source code as an escaped string. The handler is an exported async function `export const handle = async (request, response) => { ... }`.",
        "example": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n"
      },
      "fnMetadata": {
        "title": "FnMetadata",
        "type": "object",
        "description": "Metadata for a custom function (no source code). Returned in list responses and inside the `fnMetadata` envelope of a single-function response.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Function ID. Hexadecimal ObjectId.",
            "example": "64f1b2c3d4e5f6a7b8c9d0e1"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID that owns the function.",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "name": {
            "type": "string",
            "description": "Function name.",
            "example": "validateZipCode"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the function.",
            "example": "Returns true if the supplied US zip code is in a valid 5-digit format."
          },
          "language": {
            "type": "string",
            "description": "Programming language.",
            "enum": [
              "js",
              "py"
            ],
            "example": "js"
          },
          "selectedRuntime": {
            "type": "string",
            "description": "Runtime identifier.",
            "example": "nodejs22.x"
          },
          "status": {
            "type": "string",
            "description": "Lifecycle status.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Published"
          },
          "timeoutInSec": {
            "type": "integer",
            "format": "int32",
            "description": "Maximum execution time for the function, in seconds.",
            "example": 3
          },
          "tagVersionMap": {
            "type": "object",
            "description": "Map of publish tag to the function version it currently points to.",
            "additionalProperties": true,
            "example": {
              "Dev": "1",
              "Latest": "1"
            }
          },
          "lockedBy": {
            "type": "string",
            "description": "User ID currently holding the edit lock, or empty if unlocked.",
            "example": ""
          },
          "createdBy": {
            "type": "string",
            "description": "User ID that created the function.",
            "example": "user@example.com"
          },
          "createdDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the function was created.",
            "example": "2026-05-28T14:23:01Z"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "User ID that last modified the function.",
            "example": "user@example.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp of the most recent modification.",
            "example": "2026-05-28T14:23:01Z"
          }
        },
        "example": {
          "id": "64f1b2c3d4e5f6a7b8c9d0e1",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "name": "validateZipCode",
          "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
          "language": "js",
          "selectedRuntime": "nodejs22.x",
          "status": "Published",
          "timeoutInSec": 3,
          "tagVersionMap": {
            "Dev": "1",
            "Latest": "1"
          },
          "lockedBy": "",
          "createdBy": "user@example.com",
          "createdDate": "2026-05-28T14:23:01Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-28T14:23:01Z"
        },
        "$$ref": "#/components/schemas/FnMetadata"
      }
    },
    "example": {
      "fnCode": "export const handle = async (request, response) => {\n  response.data = { areaCode: String(request.inputs.ani || '').slice(-10).slice(0, 3) };\n  return response;\n}\n",
      "fnMetadata": {
        "id": "64f1b2c3d4e5f6a7b8c9d0e1",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "name": "validateZipCode",
        "description": "Returns true if the supplied US zip code is in a valid 5-digit format.",
        "language": "js",
        "selectedRuntime": "nodejs22.x",
        "status": "Published",
        "timeoutInSec": 3,
        "tagVersionMap": {
          "Dev": "1",
          "Latest": "1"
        },
        "lockedBy": "",
        "createdBy": "user@example.com",
        "createdDate": "2026-05-28T14:23:01Z",
        "lastModifiedBy": "user@example.com",
        "lastModifiedDate": "2026-05-28T14:23:01Z"
      }
    },
    "$$ref": "#/components/schemas/FnDataResp"
  }
  ```
- **`400`** — Bad Request. Causes include: function body missing, malformed payload, or duplicate function name.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`500`** — Internal Server Error.
  ```json
  {
    "title": "ErrorResponse",
    "type": "object",
    "description": "Error envelope returned for non-2xx responses.",
    "additionalProperties": true,
    "properties": {
      "code": {
        "type": "string",
        "description": "Machine-readable error code.",
        "example": "FN_NOT_FOUND"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found."
      },
      "details": {
        "type": "object",
        "description": "Optional additional context about the error.",
        "additionalProperties": true,
        "example": {
          "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
        }
      }
    },
    "example": {
      "code": "FN_NOT_FOUND",
      "message": "Custom function 64f1b2c3d4e5f6a7b8c9d0e1 was not found.",
      "details": {
        "functionId": "64f1b2c3d4e5f6a7b8c9d0e1"
      }
    },
    "$$ref": "#/components/schemas/ErrorResponse"
  }
  ```

---

## 2. Flow Orchestration: Flow Activities

### 2.1 Flow Activities: Describe an Activity

**Endpoint:** `GET /{orgId}/project/{projectId}/v2/activities/{activityName}`

Retrieve a single activity's full definition, including inputs, outputs, named ports, and the JSON Schema for its inputs — all returned inline.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `activityName` | `path` | `string` | Yes | Activity type name (e.g., `play-message`, `queue-contact`). |

#### Responses

- **`200`** — Activity definition.
  ```json
  {
    "title": "ActivityV2",
    "type": "object",
    "description": "Definition of an activity type, including its inputs, outputs, and named output ports.",
    "additionalProperties": true,
    "example": {
      "activityName": "play-message",
      "displayName": "Play Message",
      "category": "core",
      "group": "action",
      "activityType": "action",
      "inputs": [],
      "outputs": [],
      "outputPorts": [
        {
          "condition": "error",
          "label": "",
          "isErrorPath": true
        },
        {
          "condition": "default",
          "label": "default",
          "isErrorPath": false
        }
      ]
    },
    "properties": {
      "activityName": {
        "type": "string",
        "description": "Stable activity type identifier referenced by a flow node's `properties.activityName`. Read the value verbatim from this endpoint; it is not always kebab-case (for example, `SetCallerID`, `Feedback-V2`, `queue-lookup`).",
        "example": "play-message"
      },
      "displayName": {
        "type": "string",
        "description": "Human-readable name shown in authoring UIs.",
        "example": "Play Message"
      },
      "category": {
        "type": "string",
        "description": "High-level grouping the activity belongs to (for example, `core`).",
        "example": "core"
      },
      "group": {
        "type": "string",
        "description": "Group the activity belongs to. An open set; observed values include `action`, `enum-gateway`, `http-request`, `parse-activity`, `set-variable`, and `terminating-action`. Read the value verbatim rather than assuming a fixed set.",
        "example": "action"
      },
      "activityType": {
        "type": "string",
        "description": "Underlying activity classification used by the runtime (for example, `action`, `start`).",
        "example": "action"
      },
      "inputs": {
        "type": "array",
        "description": "Declared inputs for the activity.",
        "items": {
          "title": "ActivityInput",
          "type": "object",
          "description": "A single input field on an activity definition.",
          "additionalProperties": true,
          "properties": {
            "name": {
              "type": "string",
              "description": "Input field name.",
              "example": "channelType"
            },
            "type": {
              "type": "string",
              "description": "Input data type (for example, `string`, `boolean`, `int`, `object[]`).",
              "example": "string"
            },
            "required": {
              "type": "boolean",
              "description": "True if the input must be supplied.",
              "example": true
            },
            "defaultValue": {
              "description": "Default value applied when the input is not supplied. May be null. Type matches `type`.",
              "example": null
            },
            "showOnCondition": {
              "type": "string",
              "nullable": true,
              "description": "Expression controlling when this input is shown in authoring UIs, evaluated against sibling input values. Null when the input is always shown.",
              "example": "toggle == false"
            },
            "isSecure": {
              "type": "boolean",
              "description": "True if the input holds sensitive data that should be masked.",
              "example": false
            },
            "allowedValues": {
              "type": "array",
              "nullable": true,
              "description": "Enumerated allowed values for a static-choice input. Null when the input is unconstrained or resolves its choices dynamically via `choicesEndpoint`.",
              "items": {
                "type": "string"
              },
              "example": [
                "TELEPHONY",
                "WORK_ITEM"
              ]
            },
            "choicesEndpoint": {
              "type": "string",
              "nullable": true,
              "description": "Relative endpoint used to resolve choices dynamically for this input. Null when the input has no dynamic choices.",
              "example": "GET /v2/activities/play-message/inputs/audioFile/choices"
            },
            "children": {
              "type": "array",
              "description": "Nested inputs for composite/object inputs. Empty when the input has no children.",
              "items": {
                "$ref": "#/components/schemas/ActivityInput"
              }
            },
            "description": {
              "type": "string",
              "description": "Human-readable description of the input.",
              "example": "Channel type the contact arrived on."
            }
          },
          "$$ref": "#/components/schemas/ActivityInput"
        }
      },
      "outputs": {
        "type": "array",
        "description": "Declared outputs for the activity.",
        "items": {
          "title": "ActivityOutput",
          "type": "object",
          "description": "A single output field produced by an activity.",
          "additionalProperties": true,
          "properties": {
            "name": {
              "type": "string",
              "description": "Output field name.",
              "example": "callerEnteredDigits"
            },
            "type": {
              "type": "string",
              "description": "Output data type.",
              "example": "STRING"
            },
            "description": {
              "type": "string",
              "description": "Human-readable description of the output.",
              "example": "Digits the caller entered before timeout."
            }
          },
          "$$ref": "#/components/schemas/ActivityOutput"
        }
      },
      "outputPorts": {
        "type": "array",
        "description": "Output ports the activity may exit through. An edge's `condition` must match one of these ports' `condition` values.",
        "items": {
          "title": "ActivityOutputPort",
          "type": "object",
          "description": "An output port the activity may exit through. Edges reference a port via their `condition`.",
          "additionalProperties": true,
          "properties": {
            "condition": {
              "type": "string",
              "description": "Port condition. An edge's `condition` must match one of these verbatim (for example, `default`, `error`).",
              "example": "default"
            },
            "label": {
              "type": "string",
              "description": "Human-readable port label shown in authoring UIs. May be empty.",
              "example": "default"
            },
            "isErrorPath": {
              "type": "boolean",
              "description": "True if this port is the activity's error path.",
              "example": false
            }
          },
          "$$ref": "#/components/schemas/ActivityOutputPort"
        }
      }
    },
    "$$ref": "#/components/schemas/ActivityV2"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

### 2.2 Flow Activities: Get Activity Input Choices

**Endpoint:** `GET /{orgId}/project/{projectId}/v2/activities/{activityName}/inputs/{inputName}/choices`

Resolve choices for an activity input. Use this when an activity input requires a value from a predefined or dynamically resolved set (e.g., available queues, audio files, agents).

This endpoint is only valid for inputs that expose choices (an input whose definition includes `allowedValues` or a `choicesEndpoint`, as returned by `describeActivity`). Calling it for an input that does not support choices returns 400.

Pass `search` to filter the choices (type-ahead). Add `validate=true` together with `search` to do a point-lookup of a single value instead of filtering — the match is against the choice's `value` (its ID), not its display `name`. For a cascading input whose allowed values depend on a sibling input, supply the parent with `parentInputName` and `parentValue`; otherwise a cascading input returns 400.

Filtering and validation apply only to dynamic (`choicesEndpoint`-backed) inputs. A static input always returns its full enumerated list regardless of `search`/`validate`.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `activityName` | `path` | `string` | Yes | Activity type name. |
| `inputName` | `path` | `string` | Yes | Input field name. Must be an input that exposes choices (has `allowedValues` or a `choicesEndpoint`). |
| `search` | `query` | `string` | No | Search text used to filter the returned choices (type-ahead). When `validate=true`, this is instead the single value to look up. |
| `validate` | `query` | `boolean` | No | When `true` and `search` is supplied, performs a point-lookup of the single value in `search` (matched against the choice's `value`/ID) instead of filtering. |
| `parentValue` | `query` | `string` | No | Parent input value for a cascading/dynamic input (for example, the selected `channelType`). |
| `parentInputName` | `query` | `string` | No | Parent input name for a cascading/dynamic input. Required when `parentValue` is provided. |

#### Responses

- **`200`** — Resolved choices for the input, plus resolution metadata.
  ```json
  {
    "title": "ActivityInputChoices",
    "type": "object",
    "description": "Resolved choices for an activity input, returned by the activity input choices endpoint, along with resolution metadata.",
    "additionalProperties": true,
    "example": {
      "count": 2,
      "source": "static",
      "choices": [
        {
          "name": "Voice",
          "value": "TELEPHONY"
        },
        {
          "name": "Work item",
          "value": "WORK_ITEM"
        }
      ],
      "parentInputName": "",
      "parentValue": "",
      "isSearchEnabled": false,
      "resolvedInput": "channelType",
      "activity": "queue-lookup",
      "input": "channelType"
    },
    "properties": {
      "count": {
        "type": "integer",
        "description": "Number of choices returned.",
        "example": 2
      },
      "source": {
        "type": "string",
        "description": "How the choices were resolved.",
        "enum": [
          "list",
          "search",
          "validate",
          "dynamic",
          "static"
        ],
        "example": "static"
      },
      "choices": {
        "type": "array",
        "description": "The resolved choices.",
        "items": {
          "title": "ActivityChoiceEntry",
          "type": "object",
          "description": "A single resolved choice for an activity input.",
          "additionalProperties": true,
          "properties": {
            "name": {
              "type": "string",
              "description": "Human-readable label shown in authoring UIs.",
              "example": "Main Support Queue"
            },
            "value": {
              "type": "string",
              "description": "The choice value/ID, suitable for use as the activity input value.",
              "example": "Main_Support_Queue"
            }
          },
          "$$ref": "#/components/schemas/ActivityChoiceEntry"
        }
      },
      "parentInputName": {
        "type": "string",
        "description": "Parent input name echoed back for cascading resolution (empty when not cascading).",
        "example": ""
      },
      "parentValue": {
        "type": "string",
        "description": "Parent input value echoed back for cascading resolution (empty when not cascading).",
        "example": ""
      },
      "isSearchEnabled": {
        "type": "boolean",
        "description": "True when the input supports server-side search/filtering.",
        "example": false
      },
      "resolvedInput": {
        "type": "string",
        "description": "The input name the choices were resolved for.",
        "example": "channelType"
      },
      "activity": {
        "type": "string",
        "description": "The activity name the input belongs to.",
        "example": "queue-lookup"
      },
      "input": {
        "type": "string",
        "description": "The requested input name.",
        "example": "channelType"
      }
    },
    "$$ref": "#/components/schemas/ActivityInputChoices"
  }
  ```
- **`400`** — Bad Request — a cascading input was queried without its parent (`parentInputName`/`parentValue`), or the input does not support choices.
  ```json
  {
    "title": "FlowV2ErrorResponse",
    "type": "object",
    "description": "Standard error envelope returned by flow endpoints. For 400 (bad request) and 422 (validation failure), `details[]` carries field-level error information.",
    "additionalProperties": true,
    "example": {
      "code": "INVALID_FLOW",
      "message": "Flow document failed validation.",
      "details": [
        {
          "path": "/nodes/2/inputs/queue",
          "code": "UNKNOWN_QUEUE",
          "message": "Queue 'Main_Support_Quueue' was not found in the project."
        }
      ]
    },
    "properties": {
      "code": {
        "type": "string",
        "description": "Stable, machine-readable error code.",
        "example": "INVALID_FLOW"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Flow document failed validation."
      },
      "details": {
        "type": "array",
        "description": "Per-issue error details. Populated for 400 and 422 responses.",
        "items": {
          "title": "FlowV2ValidationError",
          "type": "object",
          "description": "A single validation issue against a flow document.",
          "properties": {
            "path": {
              "type": "string",
              "description": "JSON Pointer to the offending field within the flow document.",
              "example": "/nodes/2/inputs/queue"
            },
            "code": {
              "type": "string",
              "description": "Stable error code.",
              "example": "UNKNOWN_QUEUE"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Queue 'Main_Support_Quueue' was not found in the project."
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      }
    },
    "$$ref": "#/components/schemas/FlowV2ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

### 2.3 Flow Activities: List Activity Definitions

**Endpoint:** `GET /{orgId}/project/{projectId}/v2/activities`

List all available activity types with their full schemas, including inputs, outputs, ports, and descriptions. The response is sufficient on its own to construct nodes — there is no separate schema endpoint.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |

#### Responses

- **`200`** — Array of activity definitions.
  ```json
  {
    "type": "array",
    "items": {
      "title": "ActivityV2",
      "type": "object",
      "description": "Definition of an activity type, including its inputs, outputs, and named output ports.",
      "additionalProperties": true,
      "example": {
        "activityName": "play-message",
        "displayName": "Play Message",
        "category": "core",
        "group": "action",
        "activityType": "action",
        "inputs": [],
        "outputs": [],
        "outputPorts": [
          {
            "condition": "error",
            "label": "",
            "isErrorPath": true
          },
          {
            "condition": "default",
            "label": "default",
            "isErrorPath": false
          }
        ]
      },
      "properties": {
        "activityName": {
          "type": "string",
          "description": "Stable activity type identifier referenced by a flow node's `properties.activityName`. Read the value verbatim from this endpoint; it is not always kebab-case (for example, `SetCallerID`, `Feedback-V2`, `queue-lookup`).",
          "example": "play-message"
        },
        "displayName": {
          "type": "string",
          "description": "Human-readable name shown in authoring UIs.",
          "example": "Play Message"
        },
        "category": {
          "type": "string",
          "description": "High-level grouping the activity belongs to (for example, `core`).",
          "example": "core"
        },
        "group": {
          "type": "string",
          "description": "Group the activity belongs to. An open set; observed values include `action`, `enum-gateway`, `http-request`, `parse-activity`, `set-variable`, and `terminating-action`. Read the value verbatim rather than assuming a fixed set.",
          "example": "action"
        },
        "activityType": {
          "type": "string",
          "description": "Underlying activity classification used by the runtime (for example, `action`, `start`).",
          "example": "action"
        },
        "inputs": {
          "type": "array",
          "description": "Declared inputs for the activity.",
          "items": {
            "title": "ActivityInput",
            "type": "object",
            "description": "A single input field on an activity definition.",
            "additionalProperties": true,
            "properties": {
              "name": {
                "type": "string",
                "description": "Input field name.",
                "example": "channelType"
              },
              "type": {
                "type": "string",
                "description": "Input data type (for example, `string`, `boolean`, `int`, `object[]`).",
                "example": "string"
              },
              "required": {
                "type": "boolean",
                "description": "True if the input must be supplied.",
                "example": true
              },
              "defaultValue": {
                "description": "Default value applied when the input is not supplied. May be null. Type matches `type`.",
                "example": null
              },
              "showOnCondition": {
                "type": "string",
                "nullable": true,
                "description": "Expression controlling when this input is shown in authoring UIs, evaluated against sibling input values. Null when the input is always shown.",
                "example": "toggle == false"
              },
              "isSecure": {
                "type": "boolean",
                "description": "True if the input holds sensitive data that should be masked.",
                "example": false
              },
              "allowedValues": {
                "type": "array",
                "nullable": true,
                "description": "Enumerated allowed values for a static-choice input. Null when the input is unconstrained or resolves its choices dynamically via `choicesEndpoint`.",
                "items": {
                  "type": "string"
                },
                "example": [
                  "TELEPHONY",
                  "WORK_ITEM"
                ]
              },
              "choicesEndpoint": {
                "type": "string",
                "nullable": true,
                "description": "Relative endpoint used to resolve choices dynamically for this input. Null when the input has no dynamic choices.",
                "example": "GET /v2/activities/play-message/inputs/audioFile/choices"
              },
              "children": {
                "type": "array",
                "description": "Nested inputs for composite/object inputs. Empty when the input has no children.",
                "items": {
                  "$ref": "#/components/schemas/ActivityInput"
                }
              },
              "description": {
                "type": "string",
                "description": "Human-readable description of the input.",
                "example": "Channel type the contact arrived on."
              }
            },
            "$$ref": "#/components/schemas/ActivityInput"
          }
        },
        "outputs": {
          "type": "array",
          "description": "Declared outputs for the activity.",
          "items": {
            "title": "ActivityOutput",
            "type": "object",
            "description": "A single output field produced by an activity.",
            "additionalProperties": true,
            "properties": {
              "name": {
                "type": "string",
                "description": "Output field name.",
                "example": "callerEnteredDigits"
              },
              "type": {
                "type": "string",
                "description": "Output data type.",
                "example": "STRING"
              },
              "description": {
                "type": "string",
                "description": "Human-readable description of the output.",
                "example": "Digits the caller entered before timeout."
              }
            },
            "$$ref": "#/components/schemas/ActivityOutput"
          }
        },
        "outputPorts": {
          "type": "array",
          "description": "Output ports the activity may exit through. An edge's `condition` must match one of these ports' `condition` values.",
          "items": {
            "title": "ActivityOutputPort",
            "type": "object",
            "description": "An output port the activity may exit through. Edges reference a port via their `condition`.",
            "additionalProperties": true,
            "properties": {
              "condition": {
                "type": "string",
                "description": "Port condition. An edge's `condition` must match one of these verbatim (for example, `default`, `error`).",
                "example": "default"
              },
              "label": {
                "type": "string",
                "description": "Human-readable port label shown in authoring UIs. May be empty.",
                "example": "default"
              },
              "isErrorPath": {
                "type": "boolean",
                "description": "True if this port is the activity's error path.",
                "example": false
              }
            },
            "$$ref": "#/components/schemas/ActivityOutputPort"
          }
        }
      },
      "$$ref": "#/components/schemas/ActivityV2"
    },
    "example": [
      {
        "activityName": "play-message",
        "displayName": "Play Message",
        "category": "core",
        "group": "action",
        "activityType": "action"
      }
    ]
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

## 3. Flow Orchestration: Flow Event Specifications

### 3.1 Flow Event Specifications: List Event Specifications

**Endpoint:** `GET /{orgId}/project/{projectId}/v2/event-specifications`

List the event types available for use in `event_flows[]`. Each entry describes the event name, payload schema, and any contextual metadata bound when the event fires.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |

#### Responses

- **`200`** — Available event specifications, plus ready-to-paste quick-start snippets.
  ```json
  {
    "title": "EventSpecificationsResponse",
    "type": "object",
    "description": "The list of event specifications available for use in `eventFlows[]`, plus ready-to-paste quick-start snippets.",
    "additionalProperties": true,
    "example": {
      "specifications": [
        {
          "eventSourceName": "WebexContactCenter",
          "eventClassificationName": "VoiceInteractions",
          "eventSpecificationName": "ContactStartWorkflow"
        },
        {
          "eventSourceName": "WebexContactCenter",
          "eventClassificationName": "VoiceInteractions",
          "eventSpecificationName": "GlobalErrorHandling"
        }
      ],
      "quick_start": {
        "description": "Copy snippets directly into flow; backend resolves IDs from names.",
        "voice_flow_start_node": {
          "eventSourceName": "WebexContactCenter",
          "eventClassificationName": "VoiceInteractions",
          "eventSpecificationName": "ContactStartWorkflow"
        },
        "global_error_eventflow": {
          "eventSourceName": "WebexContactCenter",
          "eventClassificationName": "VoiceInteractions",
          "eventSpecificationName": "GlobalErrorHandling"
        }
      }
    },
    "properties": {
      "specifications": {
        "type": "array",
        "description": "The available event specifications.",
        "items": {
          "title": "EventSpecification",
          "type": "object",
          "description": "An event type that can be referenced from `eventFlows[]` in a flow document.",
          "additionalProperties": true,
          "properties": {
            "eventSpecificationName": {
              "type": "string",
              "description": "Event specification name. Must be used verbatim as `FlowV2EventFlow.event`.",
              "example": "ContactStartWorkflow"
            },
            "eventSourceName": {
              "type": "string",
              "description": "Name of the event source the specification belongs to.",
              "example": "WebexContactCenter"
            },
            "eventClassificationName": {
              "type": "string",
              "description": "Name of the event classification the specification belongs to.",
              "example": "VoiceInteractions"
            }
          },
          "$$ref": "#/components/schemas/EventSpecification"
        }
      },
      "quick_start": {
        "type": "object",
        "description": "Ready-to-paste start-node and global-error snippets. The backend resolves IDs from the supplied names.",
        "additionalProperties": true
      }
    },
    "$$ref": "#/components/schemas/EventSpecificationsResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

## 4. Flow Orchestration: Flow Templates

### 4.1 Flow Templates: Get a Flow Template

**Endpoint:** `GET /templates/{id}`

Retrieve a specific flow template by its ID. Use this to inspect a template's flow structure before creating a flow from it.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `path` | `string` | Yes | Template ID. |

#### Responses

- **`200`** — Template metadata and flow structure.
  ```json
  {
    "title": "FlowTemplate",
    "type": "object",
    "description": "Flow template metadata and flow structure used to seed new flows.",
    "additionalProperties": true,
    "example": {
      "id": "tmpl-customer-callback",
      "name": "Customer Callback",
      "description": "Offers a callback when estimated wait time exceeds a threshold.",
      "type": "flow"
    },
    "properties": {
      "id": {
        "type": "string",
        "description": "Template ID.",
        "example": "tmpl-customer-callback"
      },
      "name": {
        "type": "string",
        "description": "Template name.",
        "example": "Customer Callback"
      },
      "description": {
        "type": "string",
        "description": "Human-readable description of the template.",
        "example": "Offers a callback when estimated wait time exceeds a threshold."
      },
      "type": {
        "type": "string",
        "description": "Template kind. One of `flow` or `subflow`.",
        "enum": [
          "flow",
          "subflow"
        ],
        "example": "flow"
      },
      "flow": {
        "title": "FlowV2",
        "type": "object",
        "description": "Flow JSON document (formerly Flow IR / FDL 2.0). Describes a flow as top-level metadata plus arrays of nodes, edges, variables, event flows, and preferences.",
        "additionalProperties": true,
        "properties": {
          "flowName": {
            "type": "string",
            "description": "Name of the flow.",
            "example": "Customer_Support_Main"
          },
          "flowType": {
            "type": "string",
            "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
            "enum": [
              "FLOW",
              "SUBFLOW"
            ],
            "example": "FLOW"
          },
          "contactType": {
            "type": "string",
            "description": "Channel type the flow is intended for (for example, `telephony`, `customMessaging`, `workItem`, `genericAction`).",
            "example": "telephony"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the flow.",
            "example": "Routes inbound support calls to the main support queue."
          },
          "version": {
            "type": "integer",
            "format": "int64",
            "description": "Monotonically increasing version number of the document.",
            "example": 3
          },
          "status": {
            "type": "string",
            "description": "Lifecycle state of the document. One of `Draft` or `Published`.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Draft"
          },
          "nodes": {
            "type": "array",
            "description": "Activity nodes in the main flow process.",
            "items": {
              "title": "FlowV2Node",
              "type": "object",
              "description": "A node in a flow process graph. Each node represents one activity instance.",
              "additionalProperties": true,
              "properties": {
                "name": {
                  "type": "string",
                  "description": "Stable, unique node name within the flow. Used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                  "example": "PlayMessage_1"
                },
                "activityName": {
                  "type": "string",
                  "description": "Activity type this node instantiates. Must match an `activityName` returned by `listActivityDefinitions`.",
                  "example": "PlayMessage"
                },
                "inputs": {
                  "type": "object",
                  "description": "Input values for the activity, keyed by input name. Shape depends on the activity definition.",
                  "additionalProperties": true,
                  "example": {
                    "audioFile": "welcome.wav"
                  }
                },
                "outputs": {
                  "type": "object",
                  "description": "Declared output bindings for the activity, keyed by output name. Used to map activity outputs to flow variables.",
                  "additionalProperties": true,
                  "example": {}
                },
                "position": {
                  "type": "object",
                  "description": "Node position on the flow canvas.",
                  "properties": {
                    "x": {
                      "type": "number",
                      "description": "Horizontal coordinate in pixels.",
                      "example": 300
                    },
                    "y": {
                      "type": "number",
                      "description": "Vertical coordinate in pixels.",
                      "example": 200
                    }
                  }
                }
              },
              "$$ref": "#/components/schemas/FlowV2Node"
            }
          },
          "edges": {
            "type": "array",
            "description": "Edges connecting nodes in the main flow process.",
            "items": {
              "title": "FlowV2Edge",
              "type": "object",
              "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, `NewPhoneContact` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
              "additionalProperties": true,
              "properties": {
                "key": {
                  "type": "string",
                  "description": "Stable, unique edge key within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                  "example": "edge-1"
                },
                "from_node": {
                  "type": "string",
                  "description": "Name of the source node. Must reference a node in the same process.",
                  "example": "NewPhoneContact"
                },
                "from_port": {
                  "type": "string",
                  "description": "Output port name on the source node. Must match an `outputPorts[].name` exposed by the source activity definition.",
                  "example": "out"
                },
                "to_node": {
                  "type": "string",
                  "description": "Name of the target node. Must reference a node in the same process.",
                  "example": "PlayMessage_1"
                },
                "condition": {
                  "type": "string",
                  "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `NewPhoneContact` -> `out`, `defaultBranch` -> `default`.",
                  "example": "out"
                }
              },
              "$$ref": "#/components/schemas/FlowV2Edge"
            }
          },
          "variables": {
            "type": "array",
            "description": "Flow variables.",
            "items": {
              "title": "FlowV2Variable",
              "type": "object",
              "description": "A flow variable.",
              "additionalProperties": true,
              "properties": {
                "name": {
                  "type": "string",
                  "description": "Variable name.",
                  "example": "FlowVar1"
                },
                "type": {
                  "type": "string",
                  "description": "Variable data type (for example, `STRING`, `INTEGER`, `BOOLEAN`).",
                  "example": "STRING"
                },
                "value": {
                  "type": "string",
                  "description": "Default value as a string.",
                  "example": "var1"
                },
                "description": {
                  "type": "string",
                  "description": "Human-readable description of the variable.",
                  "example": ""
                },
                "isCAD": {
                  "type": "boolean",
                  "description": "True if this variable is exposed as Call-Associated Data.",
                  "example": true
                },
                "isAgentEditable": {
                  "type": "boolean",
                  "description": "True if agents can edit the variable value at runtime.",
                  "example": true
                },
                "isReportable": {
                  "type": "boolean",
                  "description": "True if the variable is included in reporting.",
                  "example": false
                },
                "isSecure": {
                  "type": "boolean",
                  "description": "True if the variable holds sensitive data and must be masked in logs and reports.",
                  "example": false
                }
              },
              "$$ref": "#/components/schemas/FlowV2Variable"
            }
          },
          "eventFlows": {
            "type": "array",
            "description": "Event-handler subflows bound to specific events.",
            "items": {
              "title": "FlowV2EventFlow",
              "type": "object",
              "description": "An event-handler subflow bound to a specific event. The subflow runs when its bound event fires.",
              "additionalProperties": true,
              "properties": {
                "event": {
                  "type": "string",
                  "description": "Name of the event this subflow handles. Must reference an event from `listEventSpecifications`.",
                  "example": "AgentDisconnected"
                },
                "nodes": {
                  "type": "array",
                  "description": "Activity nodes in the event-handler process.",
                  "items": {
                    "title": "FlowV2Node",
                    "type": "object",
                    "description": "A node in a flow process graph. Each node represents one activity instance.",
                    "additionalProperties": true,
                    "properties": {
                      "name": {
                        "type": "string",
                        "description": "Stable, unique node name within the flow. Used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                        "example": "PlayMessage_1"
                      },
                      "activityName": {
                        "type": "string",
                        "description": "Activity type this node instantiates. Must match an `activityName` returned by `listActivityDefinitions`.",
                        "example": "PlayMessage"
                      },
                      "inputs": {
                        "type": "object",
                        "description": "Input values for the activity, keyed by input name. Shape depends on the activity definition.",
                        "additionalProperties": true,
                        "example": {
                          "audioFile": "welcome.wav"
                        }
                      },
                      "outputs": {
                        "type": "object",
                        "description": "Declared output bindings for the activity, keyed by output name. Used to map activity outputs to flow variables.",
                        "additionalProperties": true,
                        "example": {}
                      },
                      "position": {
                        "type": "object",
                        "description": "Node position on the flow canvas.",
                        "properties": {
                          "x": {
                            "type": "number",
                            "description": "Horizontal coordinate in pixels.",
                            "example": 300
                          },
                          "y": {
                            "type": "number",
                            "description": "Vertical coordinate in pixels.",
                            "example": 200
                          }
                        }
                      }
                    },
                    "$$ref": "#/components/schemas/FlowV2Node"
                  }
                },
                "edges": {
                  "type": "array",
                  "description": "Edges in the event-handler process.",
                  "items": {
                    "title": "FlowV2Edge",
                    "type": "object",
                    "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, `NewPhoneContact` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
                    "additionalProperties": true,
                    "properties": {
                      "key": {
                        "type": "string",
                        "description": "Stable, unique edge key within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                        "example": "edge-1"
                      },
                      "from_node": {
                        "type": "string",
                        "description": "Name of the source node. Must reference a node in the same process.",
                        "example": "NewPhoneContact"
                      },
                      "from_port": {
                        "type": "string",
                        "description": "Output port name on the source node. Must match an `outputPorts[].name` exposed by the source activity definition.",
                        "example": "out"
                      },
                      "to_node": {
                        "type": "string",
                        "description": "Name of the target node. Must reference a node in the same process.",
                        "example": "PlayMessage_1"
                      },
                      "condition": {
                        "type": "string",
                        "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `NewPhoneContact` -> `out`, `defaultBranch` -> `default`.",
                        "example": "out"
                      }
                    },
                    "$$ref": "#/components/schemas/FlowV2Edge"
                  }
                }
              },
              "$$ref": "#/components/schemas/FlowV2EventFlow"
            }
          },
          "preferences": {
            "type": "array",
            "description": "Flow-level preferences.",
            "items": {
              "title": "FlowV2Preference",
              "type": "object",
              "description": "A flow-level preference.",
              "additionalProperties": true,
              "properties": {
                "name": {
                  "type": "string",
                  "description": "Preference name.",
                  "example": "hideSecureCADWarning"
                },
                "type": {
                  "type": "string",
                  "description": "Preference value type.",
                  "example": "Boolean"
                },
                "value": {
                  "type": "string",
                  "description": "Preference value, encoded as a string.",
                  "example": "true"
                }
              },
              "$$ref": "#/components/schemas/FlowV2Preference"
            }
          }
        },
        "example": {
          "flowName": "Customer_Support_Main",
          "flowType": "FLOW",
          "contactType": "telephony",
          "description": "Routes inbound support calls to the main support queue.",
          "version": 3,
          "status": "Draft",
          "nodes": [
            {
              "name": "NewPhoneContact",
              "activityName": "NewPhoneContact",
              "inputs": {},
              "outputs": {},
              "position": {
                "x": 100,
                "y": 200
              }
            },
            {
              "name": "PlayMessage_1",
              "activityName": "PlayMessage",
              "inputs": {
                "audioFile": "welcome.wav"
              },
              "outputs": {},
              "position": {
                "x": 300,
                "y": 200
              }
            }
          ],
          "edges": [
            {
              "key": "edge-1",
              "from_node": "NewPhoneContact",
              "from_port": "out",
              "to_node": "PlayMessage_1",
              "condition": "out"
            }
          ],
          "variables": [
            {
              "name": "FlowVar1",
              "type": "STRING",
              "value": "var1",
              "description": "",
              "isCAD": true,
              "isAgentEditable": true,
              "isReportable": false,
              "isSecure": false
            }
          ],
          "eventFlows": [],
          "preferences": [
            {
              "name": "hideSecureCADWarning",
              "type": "Boolean",
              "value": "true"
            }
          ]
        },
        "$$ref": "#/components/schemas/FlowV2"
      }
    },
    "$$ref": "#/components/schemas/FlowTemplate"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

### 4.2 Flow Templates: List Flow Templates

**Endpoint:** `GET /templates`

List available flow templates that can be used to create new flows.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `type` | `query` | `string` | No | Filter by flow or subflow. |

#### Responses

- **`200`** — Array of template metadata with IDs, names, and descriptions.
  ```json
  {
    "type": "array",
    "items": {
      "title": "FlowTemplate",
      "type": "object",
      "description": "Flow template metadata and flow structure used to seed new flows.",
      "additionalProperties": true,
      "example": {
        "id": "tmpl-customer-callback",
        "name": "Customer Callback",
        "description": "Offers a callback when estimated wait time exceeds a threshold.",
        "type": "flow"
      },
      "properties": {
        "id": {
          "type": "string",
          "description": "Template ID.",
          "example": "tmpl-customer-callback"
        },
        "name": {
          "type": "string",
          "description": "Template name.",
          "example": "Customer Callback"
        },
        "description": {
          "type": "string",
          "description": "Human-readable description of the template.",
          "example": "Offers a callback when estimated wait time exceeds a threshold."
        },
        "type": {
          "type": "string",
          "description": "Template kind. One of `flow` or `subflow`.",
          "enum": [
            "flow",
            "subflow"
          ],
          "example": "flow"
        },
        "flow": {
          "title": "FlowV2",
          "type": "object",
          "description": "Flow JSON document (formerly Flow IR / FDL 2.0). Describes a flow as top-level metadata plus arrays of nodes, edges, variables, event flows, and preferences.",
          "additionalProperties": true,
          "properties": {
            "flowName": {
              "type": "string",
              "description": "Name of the flow.",
              "example": "Customer_Support_Main"
            },
            "flowType": {
              "type": "string",
              "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
              "enum": [
                "FLOW",
                "SUBFLOW"
              ],
              "example": "FLOW"
            },
            "contactType": {
              "type": "string",
              "description": "Channel type the flow is intended for (for example, `telephony`, `customMessaging`, `workItem`, `genericAction`).",
              "example": "telephony"
            },
            "description": {
              "type": "string",
              "description": "Human-readable description of the flow.",
              "example": "Routes inbound support calls to the main support queue."
            },
            "version": {
              "type": "integer",
              "format": "int64",
              "description": "Monotonically increasing version number of the document.",
              "example": 3
            },
            "status": {
              "type": "string",
              "description": "Lifecycle state of the document. One of `Draft` or `Published`.",
              "enum": [
                "Draft",
                "Published"
              ],
              "example": "Draft"
            },
            "nodes": {
              "type": "array",
              "description": "Activity nodes in the main flow process.",
              "items": {
                "title": "FlowV2Node",
                "type": "object",
                "description": "A node in a flow process graph. Each node represents one activity instance.",
                "additionalProperties": true,
                "properties": {
                  "name": {
                    "type": "string",
                    "description": "Stable, unique node name within the flow. Used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                    "example": "PlayMessage_1"
                  },
                  "activityName": {
                    "type": "string",
                    "description": "Activity type this node instantiates. Must match an `activityName` returned by `listActivityDefinitions`.",
                    "example": "PlayMessage"
                  },
                  "inputs": {
                    "type": "object",
                    "description": "Input values for the activity, keyed by input name. Shape depends on the activity definition.",
                    "additionalProperties": true,
                    "example": {
                      "audioFile": "welcome.wav"
                    }
                  },
                  "outputs": {
                    "type": "object",
                    "description": "Declared output bindings for the activity, keyed by output name. Used to map activity outputs to flow variables.",
                    "additionalProperties": true,
                    "example": {}
                  },
                  "position": {
                    "type": "object",
                    "description": "Node position on the flow canvas.",
                    "properties": {
                      "x": {
                        "type": "number",
                        "description": "Horizontal coordinate in pixels.",
                        "example": 300
                      },
                      "y": {
                        "type": "number",
                        "description": "Vertical coordinate in pixels.",
                        "example": 200
                      }
                    }
                  }
                },
                "$$ref": "#/components/schemas/FlowV2Node"
              }
            },
            "edges": {
              "type": "array",
              "description": "Edges connecting nodes in the main flow process.",
              "items": {
                "title": "FlowV2Edge",
                "type": "object",
                "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, `NewPhoneContact` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
                "additionalProperties": true,
                "properties": {
                  "key": {
                    "type": "string",
                    "description": "Stable, unique edge key within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                    "example": "edge-1"
                  },
                  "from_node": {
                    "type": "string",
                    "description": "Name of the source node. Must reference a node in the same process.",
                    "example": "NewPhoneContact"
                  },
                  "from_port": {
                    "type": "string",
                    "description": "Output port name on the source node. Must match an `outputPorts[].name` exposed by the source activity definition.",
                    "example": "out"
                  },
                  "to_node": {
                    "type": "string",
                    "description": "Name of the target node. Must reference a node in the same process.",
                    "example": "PlayMessage_1"
                  },
                  "condition": {
                    "type": "string",
                    "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `NewPhoneContact` -> `out`, `defaultBranch` -> `default`.",
                    "example": "out"
                  }
                },
                "$$ref": "#/components/schemas/FlowV2Edge"
              }
            },
            "variables": {
              "type": "array",
              "description": "Flow variables.",
              "items": {
                "title": "FlowV2Variable",
                "type": "object",
                "description": "A flow variable.",
                "additionalProperties": true,
                "properties": {
                  "name": {
                    "type": "string",
                    "description": "Variable name.",
                    "example": "FlowVar1"
                  },
                  "type": {
                    "type": "string",
                    "description": "Variable data type (for example, `STRING`, `INTEGER`, `BOOLEAN`).",
                    "example": "STRING"
                  },
                  "value": {
                    "type": "string",
                    "description": "Default value as a string.",
                    "example": "var1"
                  },
                  "description": {
                    "type": "string",
                    "description": "Human-readable description of the variable.",
                    "example": ""
                  },
                  "isCAD": {
                    "type": "boolean",
                    "description": "True if this variable is exposed as Call-Associated Data.",
                    "example": true
                  },
                  "isAgentEditable": {
                    "type": "boolean",
                    "description": "True if agents can edit the variable value at runtime.",
                    "example": true
                  },
                  "isReportable": {
                    "type": "boolean",
                    "description": "True if the variable is included in reporting.",
                    "example": false
                  },
                  "isSecure": {
                    "type": "boolean",
                    "description": "True if the variable holds sensitive data and must be masked in logs and reports.",
                    "example": false
                  }
                },
                "$$ref": "#/components/schemas/FlowV2Variable"
              }
            },
            "eventFlows": {
              "type": "array",
              "description": "Event-handler subflows bound to specific events.",
              "items": {
                "title": "FlowV2EventFlow",
                "type": "object",
                "description": "An event-handler subflow bound to a specific event. The subflow runs when its bound event fires.",
                "additionalProperties": true,
                "properties": {
                  "event": {
                    "type": "string",
                    "description": "Name of the event this subflow handles. Must reference an event from `listEventSpecifications`.",
                    "example": "AgentDisconnected"
                  },
                  "nodes": {
                    "type": "array",
                    "description": "Activity nodes in the event-handler process.",
                    "items": {
                      "title": "FlowV2Node",
                      "type": "object",
                      "description": "A node in a flow process graph. Each node represents one activity instance.",
                      "additionalProperties": true,
                      "properties": {
                        "name": {
                          "type": "string",
                          "description": "Stable, unique node name within the flow. Used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                          "example": "PlayMessage_1"
                        },
                        "activityName": {
                          "type": "string",
                          "description": "Activity type this node instantiates. Must match an `activityName` returned by `listActivityDefinitions`.",
                          "example": "PlayMessage"
                        },
                        "inputs": {
                          "type": "object",
                          "description": "Input values for the activity, keyed by input name. Shape depends on the activity definition.",
                          "additionalProperties": true,
                          "example": {
                            "audioFile": "welcome.wav"
                          }
                        },
                        "outputs": {
                          "type": "object",
                          "description": "Declared output bindings for the activity, keyed by output name. Used to map activity outputs to flow variables.",
                          "additionalProperties": true,
                          "example": {}
                        },
                        "position": {
                          "type": "object",
                          "description": "Node position on the flow canvas.",
                          "properties": {
                            "x": {
                              "type": "number",
                              "description": "Horizontal coordinate in pixels.",
                              "example": 300
                            },
                            "y": {
                              "type": "number",
                              "description": "Vertical coordinate in pixels.",
                              "example": 200
                            }
                          }
                        }
                      },
                      "$$ref": "#/components/schemas/FlowV2Node"
                    }
                  },
                  "edges": {
                    "type": "array",
                    "description": "Edges in the event-handler process.",
                    "items": {
                      "title": "FlowV2Edge",
                      "type": "object",
                      "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, `NewPhoneContact` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
                      "additionalProperties": true,
                      "properties": {
                        "key": {
                          "type": "string",
                          "description": "Stable, unique edge key within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                          "example": "edge-1"
                        },
                        "from_node": {
                          "type": "string",
                          "description": "Name of the source node. Must reference a node in the same process.",
                          "example": "NewPhoneContact"
                        },
                        "from_port": {
                          "type": "string",
                          "description": "Output port name on the source node. Must match an `outputPorts[].name` exposed by the source activity definition.",
                          "example": "out"
                        },
                        "to_node": {
                          "type": "string",
                          "description": "Name of the target node. Must reference a node in the same process.",
                          "example": "PlayMessage_1"
                        },
                        "condition": {
                          "type": "string",
                          "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `NewPhoneContact` -> `out`, `defaultBranch` -> `default`.",
                          "example": "out"
                        }
                      },
                      "$$ref": "#/components/schemas/FlowV2Edge"
                    }
                  }
                },
                "$$ref": "#/components/schemas/FlowV2EventFlow"
              }
            },
            "preferences": {
              "type": "array",
              "description": "Flow-level preferences.",
              "items": {
                "title": "FlowV2Preference",
                "type": "object",
                "description": "A flow-level preference.",
                "additionalProperties": true,
                "properties": {
                  "name": {
                    "type": "string",
                    "description": "Preference name.",
                    "example": "hideSecureCADWarning"
                  },
                  "type": {
                    "type": "string",
                    "description": "Preference value type.",
                    "example": "Boolean"
                  },
                  "value": {
                    "type": "string",
                    "description": "Preference value, encoded as a string.",
                    "example": "true"
                  }
                },
                "$$ref": "#/components/schemas/FlowV2Preference"
              }
            }
          },
          "example": {
            "flowName": "Customer_Support_Main",
            "flowType": "FLOW",
            "contactType": "telephony",
            "description": "Routes inbound support calls to the main support queue.",
            "version": 3,
            "status": "Draft",
            "nodes": [
              {
                "name": "NewPhoneContact",
                "activityName": "NewPhoneContact",
                "inputs": {},
                "outputs": {},
                "position": {
                  "x": 100,
                  "y": 200
                }
              },
              {
                "name": "PlayMessage_1",
                "activityName": "PlayMessage",
                "inputs": {
                  "audioFile": "welcome.wav"
                },
                "outputs": {},
                "position": {
                  "x": 300,
                  "y": 200
                }
              }
            ],
            "edges": [
              {
                "key": "edge-1",
                "from_node": "NewPhoneContact",
                "from_port": "out",
                "to_node": "PlayMessage_1",
                "condition": "out"
              }
            ],
            "variables": [
              {
                "name": "FlowVar1",
                "type": "STRING",
                "value": "var1",
                "description": "",
                "isCAD": true,
                "isAgentEditable": true,
                "isReportable": false,
                "isSecure": false
              }
            ],
            "eventFlows": [],
            "preferences": [
              {
                "name": "hideSecureCADWarning",
                "type": "Boolean",
                "value": "true"
              }
            ]
          },
          "$$ref": "#/components/schemas/FlowV2"
        }
      },
      "$$ref": "#/components/schemas/FlowTemplate"
    },
    "example": [
      {
        "id": "tmpl-customer-callback",
        "name": "Customer Callback",
        "description": "Offers a callback when estimated wait time exceeds a threshold.",
        "type": "flow"
      }
    ]
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

## 5. Flow Orchestration: Flows

### 5.1 Flows: Delete a Flow or Subflow

**Endpoint:** `DELETE /{orgId}/project/{projectId}/flows/{flowId}`

Permanently deletes a flow or subflow. Flows deleted via this API are removed permanently and cannot be recovered.

Scope: `cjp:config_write`. Roles: [`Organizational Full Admin`, `Contact Center Service Admin`]

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `flowId` | `path` | `string` | Yes | ID of the flow/subflow to delete. |
| `force` | `query` | `string` | No | If 'yes', the flow is deleted even if it is still referenced by other entities. Defaults to 'no'. |
| `skipRsEPCheck` | `query` | `boolean` | No | If true, skips the check for routing strategy and entry point associations before deleting the flow. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "string",
    "example": "OK"
  }
  ```
- **`400`** — Bad Request
- **`401`** — Unauthorized
- **`403`** — Forbidden
- **`404`** — Not Found
- **`500`** — Internal Server Error

---

### 5.2 Flows: Export a Flow or Subflow

**Endpoint:** `GET /{orgId}/project/{projectId}/v2/flows/{flowId}:export`

Export a flow/subflow as a flow document for backup, migration, or version control. The exported payload includes `associatedChannels` metadata to preserve channel-specific activity behavior (for example, `customMessaging`) during re-import. If `associatedChannels` is missing or empty, the flow is treated as telephony.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `flowId` | `path` | `string` | Yes | Flow ID. |
| `version` | `query` | `string` | No | Version to export. Use 'latest' for the most recent published version, 'draft' for the working copy, or a specific version ObjectId. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Responses

- **`200`** — Flow JSON document.
  ```json
  {
    "title": "Flow",
    "type": "object",
    "description": "Flow JSON document. Describes a flow as top-level metadata plus channel metadata and arrays of nodes, edges, variables, event flows, and preferences.",
    "additionalProperties": true,
    "properties": {
      "name": {
        "type": "string",
        "description": "Name of the flow.",
        "example": "SamplePlayMessageFlow"
      },
      "flowType": {
        "type": "string",
        "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
        "enum": [
          "FLOW",
          "SUBFLOW"
        ],
        "example": "FLOW"
      },
      "associatedChannels": {
        "type": "array",
        "description": "Channels associated with the flow. Export and import payloads preserve this metadata so channel-specific activities, such as `customMessaging` activities, can be validated and resolved correctly. All entries must use the same effective `channelType` for a given flow; mixed channel types are rejected by the backend. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
        "items": {
          "title": "FlowAssociatedChannel",
          "type": "object",
          "description": "Represents a channel associated with a Flow document.",
          "required": [
            "channelType"
          ],
          "properties": {
            "channelType": {
              "type": "string",
              "minLength": 1,
              "description": "Required non-empty channel type associated with the flow document.",
              "example": "customMessaging"
            },
            "id": {
              "type": "string",
              "description": "Identifier of the associated channel. For non-telephony channels, provide the channel identifier expected by the referenced activities.",
              "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
            },
            "name": {
              "type": "string",
              "description": "Display name of the associated channel. For non-telephony channels, provide the matching channel name used by the referenced activities.",
              "example": "Task Queue 1"
            }
          },
          "$$ref": "#/components/schemas/FlowV2AssociatedChannel"
        },
        "example": [
          {
            "channelType": "customMessaging",
            "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
            "name": "Task Queue 1"
          }
        ]
      },
      "description": {
        "type": "string",
        "description": "Human-readable description of the flow.",
        "example": "Minimal sample flow: greet the caller, then disconnect"
      },
      "version": {
        "type": "integer",
        "format": "int64",
        "description": "Monotonically increasing version number of the document.",
        "example": 3
      },
      "status": {
        "type": "string",
        "description": "Lifecycle state of the document. One of `Draft` or `Published`.",
        "enum": [
          "Draft",
          "Published"
        ],
        "example": "Draft"
      },
      "nodes": {
        "type": "array",
        "description": "Activity nodes in the main flow process. The flow must include exactly one start node (`activityType: start`).",
        "items": {
          "title": "FlowNode",
          "type": "object",
          "description": "A node in a flow process graph. Each node represents one activity instance.",
          "additionalProperties": true,
          "properties": {
            "id": {
              "type": "string",
              "description": "Stable, unique node identifier within the flow.",
              "example": "node-welcome"
            },
            "name": {
              "type": "string",
              "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
              "example": "WelcomeMessage"
            },
            "activityType": {
              "type": "string",
              "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
              "example": "action"
            },
            "properties": {
              "type": "object",
              "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
              "additionalProperties": true,
              "example": {
                "activityName": "play-message",
                "prompt": {
                  "promptType": "text",
                  "text": "Thank you for calling. Goodbye.",
                  "textType": "text"
                }
              }
            }
          },
          "$$ref": "#/components/schemas/FlowV2Node"
        }
      },
      "edges": {
        "type": "array",
        "description": "Edges connecting nodes in the main flow process.",
        "items": {
          "title": "FlowEdge",
          "type": "object",
          "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
          "additionalProperties": true,
          "properties": {
            "id": {
              "type": "string",
              "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
              "example": "edge-1"
            },
            "from": {
              "type": "string",
              "description": "Name of the source node. Must reference a node in the same process.",
              "example": "NewContact"
            },
            "to": {
              "type": "string",
              "description": "Name of the target node. Must reference a node in the same process.",
              "example": "WelcomeMessage"
            },
            "condition": {
              "type": "string",
              "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
              "example": "out"
            },
            "properties": {
              "type": "object",
              "description": "Optional edge properties (for example, the condition value for a branching port).",
              "additionalProperties": true,
              "example": {}
            }
          },
          "$$ref": "#/components/schemas/FlowV2Edge"
        }
      },
      "variables": {
        "type": "array",
        "description": "Flow variables.",
        "items": {
          "title": "FlowVariable",
          "type": "object",
          "description": "A flow variable.",
          "additionalProperties": true,
          "properties": {
            "name": {
              "type": "string",
              "description": "Variable name.",
              "example": "FlowVar1"
            },
            "type": {
              "type": "string",
              "description": "Variable data type (for example, `STRING`, `INTEGER`, `BOOLEAN`).",
              "example": "STRING"
            },
            "value": {
              "type": "string",
              "description": "Default value as a string.",
              "example": "var1"
            },
            "description": {
              "type": "string",
              "description": "Human-readable description of the variable.",
              "example": ""
            },
            "isCAD": {
              "type": "boolean",
              "description": "True if this variable is exposed as Call-Associated Data.",
              "example": true
            },
            "isAgentEditable": {
              "type": "boolean",
              "description": "True if agents can edit the variable value at runtime.",
              "example": true
            },
            "isReportable": {
              "type": "boolean",
              "description": "True if the variable is included in reporting.",
              "example": false
            },
            "isSecure": {
              "type": "boolean",
              "description": "True if the variable holds sensitive data and must be masked in logs and reports.",
              "example": false
            }
          },
          "$$ref": "#/components/schemas/FlowV2Variable"
        }
      },
      "eventFlows": {
        "title": "FlowEventFlow",
        "type": "object",
        "description": "Event-handler process (nodes and edges) that runs when a bound event fires.",
        "additionalProperties": true,
        "properties": {
          "nodes": {
            "type": "array",
            "description": "Activity nodes in the event-handler process.",
            "items": {
              "title": "FlowNode",
              "type": "object",
              "description": "A node in a flow process graph. Each node represents one activity instance.",
              "additionalProperties": true,
              "properties": {
                "id": {
                  "type": "string",
                  "description": "Stable, unique node identifier within the flow.",
                  "example": "node-welcome"
                },
                "name": {
                  "type": "string",
                  "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                  "example": "WelcomeMessage"
                },
                "activityType": {
                  "type": "string",
                  "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
                  "example": "action"
                },
                "properties": {
                  "type": "object",
                  "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
                  "additionalProperties": true,
                  "example": {
                    "activityName": "play-message",
                    "prompt": {
                      "promptType": "text",
                      "text": "Thank you for calling. Goodbye.",
                      "textType": "text"
                    }
                  }
                }
              },
              "$$ref": "#/components/schemas/FlowV2Node"
            }
          },
          "edges": {
            "type": "array",
            "description": "Edges in the event-handler process.",
            "items": {
              "title": "FlowEdge",
              "type": "object",
              "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
              "additionalProperties": true,
              "properties": {
                "id": {
                  "type": "string",
                  "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                  "example": "edge-1"
                },
                "from": {
                  "type": "string",
                  "description": "Name of the source node. Must reference a node in the same process.",
                  "example": "NewContact"
                },
                "to": {
                  "type": "string",
                  "description": "Name of the target node. Must reference a node in the same process.",
                  "example": "WelcomeMessage"
                },
                "condition": {
                  "type": "string",
                  "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
                  "example": "out"
                },
                "properties": {
                  "type": "object",
                  "description": "Optional edge properties (for example, the condition value for a branching port).",
                  "additionalProperties": true,
                  "example": {}
                }
              },
              "$$ref": "#/components/schemas/FlowV2Edge"
            }
          }
        }
      },
      "preferences": {
        "type": "array",
        "description": "Flow-level preferences.",
        "items": {
          "title": "FlowPreference",
          "type": "object",
          "description": "A flow-level preference.",
          "additionalProperties": true,
          "properties": {
            "name": {
              "type": "string",
              "description": "Preference name.",
              "example": "hideSecureCADWarning"
            },
            "type": {
              "type": "string",
              "description": "Preference value type.",
              "example": "Boolean"
            },
            "value": {
              "type": "string",
              "description": "Preference value, encoded as a string.",
              "example": "true"
            }
          },
          "$$ref": "#/components/schemas/FlowV2Preference"
        }
      }
    },
    "example": {
      "name": "SamplePlayMessageFlow",
      "flowType": "FLOW",
      "description": "Minimal sample flow: greet the caller, then disconnect",
      "variables": [],
      "nodes": [
        {
          "id": "node-start",
          "name": "NewContact",
          "activityType": "start",
          "properties": {
            "activityName": "start",
            "flowType": {
              "eventSourceName": "WebexContactCenter",
              "eventClassificationName": "VoiceInteractions",
              "eventSpecificationName": "ContactStartWorkflow"
            }
          }
        },
        {
          "id": "node-welcome",
          "name": "WelcomeMessage",
          "activityType": "action",
          "properties": {
            "activityName": "play-message",
            "prompt": {
              "promptType": "text",
              "text": "Thank you for calling. Goodbye.",
              "textType": "text"
            }
          }
        },
        {
          "id": "node-end",
          "name": "DisconnectContact",
          "activityType": "end",
          "properties": {
            "activityName": "disconnect-contact"
          }
        }
      ],
      "edges": [
        {
          "id": "edge-1",
          "from": "NewContact",
          "to": "WelcomeMessage",
          "condition": "out",
          "properties": {}
        },
        {
          "id": "edge-2",
          "from": "WelcomeMessage",
          "to": "DisconnectContact",
          "condition": "default",
          "properties": {}
        }
      ],
      "eventFlows": {
        "nodes": [
          {
            "id": "event-global-error",
            "name": "GlobalErrorHandling",
            "activityType": "event",
            "properties": {
              "activityName": "event",
              "eventSourceName": "WebexContactCenter",
              "eventClassificationName": "VoiceInteractions",
              "eventSpecificationName": "GlobalErrorHandling"
            }
          },
          {
            "id": "event-end",
            "name": "EndOnError",
            "activityType": "end",
            "properties": {
              "activityName": "disconnect-contact"
            }
          }
        ],
        "edges": [
          {
            "id": "event-edge-1",
            "from": "GlobalErrorHandling",
            "to": "EndOnError",
            "condition": "out",
            "properties": {}
          }
        ]
      }
    },
    "$$ref": "#/components/schemas/FlowV2"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

### 5.3 Flows: Get a Flow or Subflow

**Endpoint:** `GET /{orgId}/project/{projectId}/v2/flows/{flowId}`

Retrieve the current draft of a flow/subflow as a flow document. To fetch a specific published version, use the `:export` endpoint. The response includes channel metadata (for example, `associatedChannels`) used by channel-specific activities such as `customMessaging`. If `associatedChannels` is missing or empty, the flow is treated as telephony.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `flowId` | `path` | `string` | Yes | Flow ID. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Responses

- **`200`** — Flow JSON document.
  ```json
  {
    "title": "Flow",
    "type": "object",
    "description": "Flow JSON document. Describes a flow as top-level metadata plus channel metadata and arrays of nodes, edges, variables, event flows, and preferences.",
    "additionalProperties": true,
    "properties": {
      "name": {
        "type": "string",
        "description": "Name of the flow.",
        "example": "SamplePlayMessageFlow"
      },
      "flowType": {
        "type": "string",
        "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
        "enum": [
          "FLOW",
          "SUBFLOW"
        ],
        "example": "FLOW"
      },
      "associatedChannels": {
        "type": "array",
        "description": "Channels associated with the flow. Export and import payloads preserve this metadata so channel-specific activities, such as `customMessaging` activities, can be validated and resolved correctly. All entries must use the same effective `channelType` for a given flow; mixed channel types are rejected by the backend. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
        "items": {
          "title": "FlowAssociatedChannel",
          "type": "object",
          "description": "Represents a channel associated with a Flow document.",
          "required": [
            "channelType"
          ],
          "properties": {
            "channelType": {
              "type": "string",
              "minLength": 1,
              "description": "Required non-empty channel type associated with the flow document.",
              "example": "customMessaging"
            },
            "id": {
              "type": "string",
              "description": "Identifier of the associated channel. For non-telephony channels, provide the channel identifier expected by the referenced activities.",
              "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
            },
            "name": {
              "type": "string",
              "description": "Display name of the associated channel. For non-telephony channels, provide the matching channel name used by the referenced activities.",
              "example": "Task Queue 1"
            }
          },
          "$$ref": "#/components/schemas/FlowV2AssociatedChannel"
        },
        "example": [
          {
            "channelType": "customMessaging",
            "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
            "name": "Task Queue 1"
          }
        ]
      },
      "description": {
        "type": "string",
        "description": "Human-readable description of the flow.",
        "example": "Minimal sample flow: greet the caller, then disconnect"
      },
      "version": {
        "type": "integer",
        "format": "int64",
        "description": "Monotonically increasing version number of the document.",
        "example": 3
      },
      "status": {
        "type": "string",
        "description": "Lifecycle state of the document. One of `Draft` or `Published`.",
        "enum": [
          "Draft",
          "Published"
        ],
        "example": "Draft"
      },
      "nodes": {
        "type": "array",
        "description": "Activity nodes in the main flow process. The flow must include exactly one start node (`activityType: start`).",
        "items": {
          "title": "FlowNode",
          "type": "object",
          "description": "A node in a flow process graph. Each node represents one activity instance.",
          "additionalProperties": true,
          "properties": {
            "id": {
              "type": "string",
              "description": "Stable, unique node identifier within the flow.",
              "example": "node-welcome"
            },
            "name": {
              "type": "string",
              "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
              "example": "WelcomeMessage"
            },
            "activityType": {
              "type": "string",
              "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
              "example": "action"
            },
            "properties": {
              "type": "object",
              "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
              "additionalProperties": true,
              "example": {
                "activityName": "play-message",
                "prompt": {
                  "promptType": "text",
                  "text": "Thank you for calling. Goodbye.",
                  "textType": "text"
                }
              }
            }
          },
          "$$ref": "#/components/schemas/FlowV2Node"
        }
      },
      "edges": {
        "type": "array",
        "description": "Edges connecting nodes in the main flow process.",
        "items": {
          "title": "FlowEdge",
          "type": "object",
          "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
          "additionalProperties": true,
          "properties": {
            "id": {
              "type": "string",
              "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
              "example": "edge-1"
            },
            "from": {
              "type": "string",
              "description": "Name of the source node. Must reference a node in the same process.",
              "example": "NewContact"
            },
            "to": {
              "type": "string",
              "description": "Name of the target node. Must reference a node in the same process.",
              "example": "WelcomeMessage"
            },
            "condition": {
              "type": "string",
              "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
              "example": "out"
            },
            "properties": {
              "type": "object",
              "description": "Optional edge properties (for example, the condition value for a branching port).",
              "additionalProperties": true,
              "example": {}
            }
          },
          "$$ref": "#/components/schemas/FlowV2Edge"
        }
      },
      "variables": {
        "type": "array",
        "description": "Flow variables.",
        "items": {
          "title": "FlowVariable",
          "type": "object",
          "description": "A flow variable.",
          "additionalProperties": true,
          "properties": {
            "name": {
              "type": "string",
              "description": "Variable name.",
              "example": "FlowVar1"
            },
            "type": {
              "type": "string",
              "description": "Variable data type (for example, `STRING`, `INTEGER`, `BOOLEAN`).",
              "example": "STRING"
            },
            "value": {
              "type": "string",
              "description": "Default value as a string.",
              "example": "var1"
            },
            "description": {
              "type": "string",
              "description": "Human-readable description of the variable.",
              "example": ""
            },
            "isCAD": {
              "type": "boolean",
              "description": "True if this variable is exposed as Call-Associated Data.",
              "example": true
            },
            "isAgentEditable": {
              "type": "boolean",
              "description": "True if agents can edit the variable value at runtime.",
              "example": true
            },
            "isReportable": {
              "type": "boolean",
              "description": "True if the variable is included in reporting.",
              "example": false
            },
            "isSecure": {
              "type": "boolean",
              "description": "True if the variable holds sensitive data and must be masked in logs and reports.",
              "example": false
            }
          },
          "$$ref": "#/components/schemas/FlowV2Variable"
        }
      },
      "eventFlows": {
        "title": "FlowEventFlow",
        "type": "object",
        "description": "Event-handler process (nodes and edges) that runs when a bound event fires.",
        "additionalProperties": true,
        "properties": {
          "nodes": {
            "type": "array",
            "description": "Activity nodes in the event-handler process.",
            "items": {
              "title": "FlowNode",
              "type": "object",
              "description": "A node in a flow process graph. Each node represents one activity instance.",
              "additionalProperties": true,
              "properties": {
                "id": {
                  "type": "string",
                  "description": "Stable, unique node identifier within the flow.",
                  "example": "node-welcome"
                },
                "name": {
                  "type": "string",
                  "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                  "example": "WelcomeMessage"
                },
                "activityType": {
                  "type": "string",
                  "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
                  "example": "action"
                },
                "properties": {
                  "type": "object",
                  "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
                  "additionalProperties": true,
                  "example": {
                    "activityName": "play-message",
                    "prompt": {
                      "promptType": "text",
                      "text": "Thank you for calling. Goodbye.",
                      "textType": "text"
                    }
                  }
                }
              },
              "$$ref": "#/components/schemas/FlowV2Node"
            }
          },
          "edges": {
            "type": "array",
            "description": "Edges in the event-handler process.",
            "items": {
              "title": "FlowEdge",
              "type": "object",
              "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
              "additionalProperties": true,
              "properties": {
                "id": {
                  "type": "string",
                  "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                  "example": "edge-1"
                },
                "from": {
                  "type": "string",
                  "description": "Name of the source node. Must reference a node in the same process.",
                  "example": "NewContact"
                },
                "to": {
                  "type": "string",
                  "description": "Name of the target node. Must reference a node in the same process.",
                  "example": "WelcomeMessage"
                },
                "condition": {
                  "type": "string",
                  "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
                  "example": "out"
                },
                "properties": {
                  "type": "object",
                  "description": "Optional edge properties (for example, the condition value for a branching port).",
                  "additionalProperties": true,
                  "example": {}
                }
              },
              "$$ref": "#/components/schemas/FlowV2Edge"
            }
          }
        }
      },
      "preferences": {
        "type": "array",
        "description": "Flow-level preferences.",
        "items": {
          "title": "FlowPreference",
          "type": "object",
          "description": "A flow-level preference.",
          "additionalProperties": true,
          "properties": {
            "name": {
              "type": "string",
              "description": "Preference name.",
              "example": "hideSecureCADWarning"
            },
            "type": {
              "type": "string",
              "description": "Preference value type.",
              "example": "Boolean"
            },
            "value": {
              "type": "string",
              "description": "Preference value, encoded as a string.",
              "example": "true"
            }
          },
          "$$ref": "#/components/schemas/FlowV2Preference"
        }
      }
    },
    "example": {
      "name": "SamplePlayMessageFlow",
      "flowType": "FLOW",
      "description": "Minimal sample flow: greet the caller, then disconnect",
      "variables": [],
      "nodes": [
        {
          "id": "node-start",
          "name": "NewContact",
          "activityType": "start",
          "properties": {
            "activityName": "start",
            "flowType": {
              "eventSourceName": "WebexContactCenter",
              "eventClassificationName": "VoiceInteractions",
              "eventSpecificationName": "ContactStartWorkflow"
            }
          }
        },
        {
          "id": "node-welcome",
          "name": "WelcomeMessage",
          "activityType": "action",
          "properties": {
            "activityName": "play-message",
            "prompt": {
              "promptType": "text",
              "text": "Thank you for calling. Goodbye.",
              "textType": "text"
            }
          }
        },
        {
          "id": "node-end",
          "name": "DisconnectContact",
          "activityType": "end",
          "properties": {
            "activityName": "disconnect-contact"
          }
        }
      ],
      "edges": [
        {
          "id": "edge-1",
          "from": "NewContact",
          "to": "WelcomeMessage",
          "condition": "out",
          "properties": {}
        },
        {
          "id": "edge-2",
          "from": "WelcomeMessage",
          "to": "DisconnectContact",
          "condition": "default",
          "properties": {}
        }
      ],
      "eventFlows": {
        "nodes": [
          {
            "id": "event-global-error",
            "name": "GlobalErrorHandling",
            "activityType": "event",
            "properties": {
              "activityName": "event",
              "eventSourceName": "WebexContactCenter",
              "eventClassificationName": "VoiceInteractions",
              "eventSpecificationName": "GlobalErrorHandling"
            }
          },
          {
            "id": "event-end",
            "name": "EndOnError",
            "activityType": "end",
            "properties": {
              "activityName": "disconnect-contact"
            }
          }
        ],
        "edges": [
          {
            "id": "event-edge-1",
            "from": "GlobalErrorHandling",
            "to": "EndOnError",
            "condition": "out",
            "properties": {}
          }
        ]
      }
    },
    "$$ref": "#/components/schemas/FlowV2"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

### 5.4 Flows: Import a Flow or Subflow

**Endpoint:** `POST /{orgId}/project/{projectId}/v2/flows:import`

Import a new flow/subflow from a flow definition. Creates the flow/subflow in draft state and returns the assigned flow metadata, including `flowId`. Include `associatedChannels` in the payload when the flow contains channel-specific activities (for example, `customMessaging`) so channel references can be resolved correctly during import. If `associatedChannels` is missing or empty, the import is treated as a telephony flow. For `FLOW` imports, blank or whitespace-only `associatedChannels[].channelType` values are rejected.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `overwrite` | `query` | `boolean` | No | If true, replaces an existing flow with the same name. Defaults to false. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Request Body Schema

Flow JSON document to import. For `FLOW` imports, blank or whitespace-only `associatedChannels[].channelType` values are rejected.

```json
{
  "title": "Flow",
  "type": "object",
  "description": "Flow JSON document. Describes a flow as top-level metadata plus channel metadata and arrays of nodes, edges, variables, event flows, and preferences.",
  "additionalProperties": true,
  "properties": {
    "name": {
      "type": "string",
      "description": "Name of the flow.",
      "example": "SamplePlayMessageFlow"
    },
    "flowType": {
      "type": "string",
      "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
      "enum": [
        "FLOW",
        "SUBFLOW"
      ],
      "example": "FLOW"
    },
    "associatedChannels": {
      "type": "array",
      "description": "Channels associated with the flow. Export and import payloads preserve this metadata so channel-specific activities, such as `customMessaging` activities, can be validated and resolved correctly. All entries must use the same effective `channelType` for a given flow; mixed channel types are rejected by the backend. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
      "items": {
        "title": "FlowAssociatedChannel",
        "type": "object",
        "description": "Represents a channel associated with a Flow document.",
        "required": [
          "channelType"
        ],
        "properties": {
          "channelType": {
            "type": "string",
            "minLength": 1,
            "description": "Required non-empty channel type associated with the flow document.",
            "example": "customMessaging"
          },
          "id": {
            "type": "string",
            "description": "Identifier of the associated channel. For non-telephony channels, provide the channel identifier expected by the referenced activities.",
            "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
          },
          "name": {
            "type": "string",
            "description": "Display name of the associated channel. For non-telephony channels, provide the matching channel name used by the referenced activities.",
            "example": "Task Queue 1"
          }
        },
        "$$ref": "#/components/schemas/FlowV2AssociatedChannel"
      },
      "example": [
        {
          "channelType": "customMessaging",
          "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
          "name": "Task Queue 1"
        }
      ]
    },
    "description": {
      "type": "string",
      "description": "Human-readable description of the flow.",
      "example": "Minimal sample flow: greet the caller, then disconnect"
    },
    "version": {
      "type": "integer",
      "format": "int64",
      "description": "Monotonically increasing version number of the document.",
      "example": 3
    },
    "status": {
      "type": "string",
      "description": "Lifecycle state of the document. One of `Draft` or `Published`.",
      "enum": [
        "Draft",
        "Published"
      ],
      "example": "Draft"
    },
    "nodes": {
      "type": "array",
      "description": "Activity nodes in the main flow process. The flow must include exactly one start node (`activityType: start`).",
      "items": {
        "title": "FlowNode",
        "type": "object",
        "description": "A node in a flow process graph. Each node represents one activity instance.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Stable, unique node identifier within the flow.",
            "example": "node-welcome"
          },
          "name": {
            "type": "string",
            "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
            "example": "WelcomeMessage"
          },
          "activityType": {
            "type": "string",
            "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
            "example": "action"
          },
          "properties": {
            "type": "object",
            "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
            "additionalProperties": true,
            "example": {
              "activityName": "play-message",
              "prompt": {
                "promptType": "text",
                "text": "Thank you for calling. Goodbye.",
                "textType": "text"
              }
            }
          }
        },
        "$$ref": "#/components/schemas/FlowV2Node"
      }
    },
    "edges": {
      "type": "array",
      "description": "Edges connecting nodes in the main flow process.",
      "items": {
        "title": "FlowEdge",
        "type": "object",
        "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
            "example": "edge-1"
          },
          "from": {
            "type": "string",
            "description": "Name of the source node. Must reference a node in the same process.",
            "example": "NewContact"
          },
          "to": {
            "type": "string",
            "description": "Name of the target node. Must reference a node in the same process.",
            "example": "WelcomeMessage"
          },
          "condition": {
            "type": "string",
            "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
            "example": "out"
          },
          "properties": {
            "type": "object",
            "description": "Optional edge properties (for example, the condition value for a branching port).",
            "additionalProperties": true,
            "example": {}
          }
        },
        "$$ref": "#/components/schemas/FlowV2Edge"
      }
    },
    "variables": {
      "type": "array",
      "description": "Flow variables.",
      "items": {
        "title": "FlowVariable",
        "type": "object",
        "description": "A flow variable.",
        "additionalProperties": true,
        "properties": {
          "name": {
            "type": "string",
            "description": "Variable name.",
            "example": "FlowVar1"
          },
          "type": {
            "type": "string",
            "description": "Variable data type (for example, `STRING`, `INTEGER`, `BOOLEAN`).",
            "example": "STRING"
          },
          "value": {
            "type": "string",
            "description": "Default value as a string.",
            "example": "var1"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the variable.",
            "example": ""
          },
          "isCAD": {
            "type": "boolean",
            "description": "True if this variable is exposed as Call-Associated Data.",
            "example": true
          },
          "isAgentEditable": {
            "type": "boolean",
            "description": "True if agents can edit the variable value at runtime.",
            "example": true
          },
          "isReportable": {
            "type": "boolean",
            "description": "True if the variable is included in reporting.",
            "example": false
          },
          "isSecure": {
            "type": "boolean",
            "description": "True if the variable holds sensitive data and must be masked in logs and reports.",
            "example": false
          }
        },
        "$$ref": "#/components/schemas/FlowV2Variable"
      }
    },
    "eventFlows": {
      "title": "FlowEventFlow",
      "type": "object",
      "description": "Event-handler process (nodes and edges) that runs when a bound event fires.",
      "additionalProperties": true,
      "properties": {
        "nodes": {
          "type": "array",
          "description": "Activity nodes in the event-handler process.",
          "items": {
            "title": "FlowNode",
            "type": "object",
            "description": "A node in a flow process graph. Each node represents one activity instance.",
            "additionalProperties": true,
            "properties": {
              "id": {
                "type": "string",
                "description": "Stable, unique node identifier within the flow.",
                "example": "node-welcome"
              },
              "name": {
                "type": "string",
                "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                "example": "WelcomeMessage"
              },
              "activityType": {
                "type": "string",
                "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
                "example": "action"
              },
              "properties": {
                "type": "object",
                "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
                "additionalProperties": true,
                "example": {
                  "activityName": "play-message",
                  "prompt": {
                    "promptType": "text",
                    "text": "Thank you for calling. Goodbye.",
                    "textType": "text"
                  }
                }
              }
            },
            "$$ref": "#/components/schemas/FlowV2Node"
          }
        },
        "edges": {
          "type": "array",
          "description": "Edges in the event-handler process.",
          "items": {
            "title": "FlowEdge",
            "type": "object",
            "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
            "additionalProperties": true,
            "properties": {
              "id": {
                "type": "string",
                "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                "example": "edge-1"
              },
              "from": {
                "type": "string",
                "description": "Name of the source node. Must reference a node in the same process.",
                "example": "NewContact"
              },
              "to": {
                "type": "string",
                "description": "Name of the target node. Must reference a node in the same process.",
                "example": "WelcomeMessage"
              },
              "condition": {
                "type": "string",
                "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
                "example": "out"
              },
              "properties": {
                "type": "object",
                "description": "Optional edge properties (for example, the condition value for a branching port).",
                "additionalProperties": true,
                "example": {}
              }
            },
            "$$ref": "#/components/schemas/FlowV2Edge"
          }
        }
      }
    },
    "preferences": {
      "type": "array",
      "description": "Flow-level preferences.",
      "items": {
        "title": "FlowPreference",
        "type": "object",
        "description": "A flow-level preference.",
        "additionalProperties": true,
        "properties": {
          "name": {
            "type": "string",
            "description": "Preference name.",
            "example": "hideSecureCADWarning"
          },
          "type": {
            "type": "string",
            "description": "Preference value type.",
            "example": "Boolean"
          },
          "value": {
            "type": "string",
            "description": "Preference value, encoded as a string.",
            "example": "true"
          }
        },
        "$$ref": "#/components/schemas/FlowV2Preference"
      }
    }
  },
  "example": {
    "name": "SamplePlayMessageFlow",
    "flowType": "FLOW",
    "description": "Minimal sample flow: greet the caller, then disconnect",
    "variables": [],
    "nodes": [
      {
        "id": "node-start",
        "name": "NewContact",
        "activityType": "start",
        "properties": {
          "activityName": "start",
          "flowType": {
            "eventSourceName": "WebexContactCenter",
            "eventClassificationName": "VoiceInteractions",
            "eventSpecificationName": "ContactStartWorkflow"
          }
        }
      },
      {
        "id": "node-welcome",
        "name": "WelcomeMessage",
        "activityType": "action",
        "properties": {
          "activityName": "play-message",
          "prompt": {
            "promptType": "text",
            "text": "Thank you for calling. Goodbye.",
            "textType": "text"
          }
        }
      },
      {
        "id": "node-end",
        "name": "DisconnectContact",
        "activityType": "end",
        "properties": {
          "activityName": "disconnect-contact"
        }
      }
    ],
    "edges": [
      {
        "id": "edge-1",
        "from": "NewContact",
        "to": "WelcomeMessage",
        "condition": "out",
        "properties": {}
      },
      {
        "id": "edge-2",
        "from": "WelcomeMessage",
        "to": "DisconnectContact",
        "condition": "default",
        "properties": {}
      }
    ],
    "eventFlows": {
      "nodes": [
        {
          "id": "event-global-error",
          "name": "GlobalErrorHandling",
          "activityType": "event",
          "properties": {
            "activityName": "event",
            "eventSourceName": "WebexContactCenter",
            "eventClassificationName": "VoiceInteractions",
            "eventSpecificationName": "GlobalErrorHandling"
          }
        },
        {
          "id": "event-end",
          "name": "EndOnError",
          "activityType": "end",
          "properties": {
            "activityName": "disconnect-contact"
          }
        }
      ],
      "edges": [
        {
          "id": "event-edge-1",
          "from": "GlobalErrorHandling",
          "to": "EndOnError",
          "condition": "out",
          "properties": {}
        }
      ]
    }
  },
  "$$ref": "#/components/schemas/FlowV2"
}
```

#### Responses

- **`201`** — Created — flow metadata including the assigned `flowId`.
  ```json
  {
    "title": "FlowMetadata",
    "type": "object",
    "description": "Result envelope returned for a flow on import, save draft, and patch draft. The persisted flow document is returned under `flow` (the server-assigned flow ID is `flow.id`), alongside any preflight warnings raised during the operation.",
    "additionalProperties": true,
    "properties": {
      "flow": {
        "title": "FlowSummary",
        "type": "object",
        "description": "The persisted flow document, including the server-assigned `id`.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Server-assigned flow ID.",
            "example": "661c7bc712eaf357de7e4aeb"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID that owns the flow.",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "version": {
            "type": "integer",
            "format": "int64",
            "description": "Current version number of the flow document.",
            "example": 0
          },
          "flowType": {
            "type": "string",
            "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
            "enum": [
              "FLOW",
              "SUBFLOW"
            ],
            "example": "FLOW"
          },
          "name": {
            "type": "string",
            "description": "Flow name.",
            "example": "SamplePlayMessageFlow"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the flow.",
            "example": "Minimal sample flow: greet the caller, then disconnect"
          },
          "status": {
            "type": "string",
            "description": "Lifecycle state. One of `Draft` or `Published`.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Draft"
          },
          "createdBy": {
            "type": "string",
            "description": "User ID that created the flow.",
            "example": "user@example.com"
          },
          "associatedChannels": {
            "type": "array",
            "description": "Channels associated with the flow. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
            "items": {
              "title": "FlowAssociatedChannel",
              "type": "object",
              "description": "Represents a channel associated with a Flow document.",
              "required": [
                "channelType"
              ],
              "properties": {
                "channelType": {
                  "type": "string",
                  "minLength": 1,
                  "description": "Required non-empty channel type associated with the flow document.",
                  "example": "customMessaging"
                },
                "id": {
                  "type": "string",
                  "description": "Identifier of the associated channel. For non-telephony channels, provide the channel identifier expected by the referenced activities.",
                  "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
                },
                "name": {
                  "type": "string",
                  "description": "Display name of the associated channel. For non-telephony channels, provide the matching channel name used by the referenced activities.",
                  "example": "Task Queue 1"
                }
              },
              "$$ref": "#/components/schemas/FlowV2AssociatedChannel"
            },
            "example": [
              {
                "channelType": "customMessaging",
                "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
                "name": "Task Queue 1"
              }
            ]
          },
          "createdDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the flow was first created.",
            "example": "2026-01-15T09:12:00.000Z"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "User ID that last modified the flow.",
            "example": "user@example.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the flow was last modified.",
            "example": "2026-05-20T14:30:00.000Z"
          }
        },
        "example": {
          "id": "661c7bc712eaf357de7e4aeb",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "version": 0,
          "flowType": "FLOW",
          "name": "SamplePlayMessageFlow",
          "description": "Minimal sample flow: greet the caller, then disconnect",
          "status": "Draft",
          "createdBy": "user@example.com",
          "createdDate": "2026-01-15T09:12:00.000Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-20T14:30:00.000Z"
        }
      },
      "preflightWarnings": {
        "type": "array",
        "description": "Non-blocking warnings raised while persisting the flow (for example, references that resolve but are flagged for review). Empty when there are none.",
        "items": {
          "type": "object",
          "additionalProperties": true
        },
        "example": []
      },
      "preflightWarningsCount": {
        "type": "integer",
        "format": "int32",
        "description": "Number of entries in `preflightWarnings`.",
        "example": 0
      }
    },
    "example": {
      "flow": {
        "id": "661c7bc712eaf357de7e4aeb",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "version": 0,
        "flowType": "FLOW",
        "name": "SamplePlayMessageFlow",
        "description": "Minimal sample flow: greet the caller, then disconnect",
        "status": "Draft",
        "createdBy": "user@example.com",
        "createdDate": "2026-01-15T09:12:00.000Z",
        "lastModifiedBy": "user@example.com",
        "lastModifiedDate": "2026-05-20T14:30:00.000Z"
      },
      "preflightWarnings": [],
      "preflightWarningsCount": 0
    },
    "$$ref": "#/components/schemas/FlowV2Metadata"
  }
  ```
- **`400`** — Bad Request.
  ```json
  {
    "title": "FlowErrorResponse",
    "type": "object",
    "description": "Standard error envelope returned by flow endpoints. For 400 (bad request) and 422 (validation failure), `details[]` carries field-level error information.",
    "additionalProperties": true,
    "example": {
      "code": "INVALID_FLOW",
      "message": "Flow document failed validation.",
      "details": [
        {
          "path": "/nodes/2/inputs/queue",
          "code": "UNKNOWN_QUEUE",
          "message": "Queue 'Main_Support_Quueue' was not found in the project."
        }
      ]
    },
    "properties": {
      "code": {
        "type": "string",
        "description": "Stable, machine-readable error code.",
        "example": "INVALID_FLOW"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Flow document failed validation."
      },
      "details": {
        "type": "array",
        "description": "Per-issue error details. Populated for 400 and 422 responses.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      }
    },
    "$$ref": "#/components/schemas/FlowV2ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`409`** — Conflict — a flow with the same name already exists and `overwrite` is false.
  ```json
  {
    "title": "FlowErrorResponse",
    "type": "object",
    "description": "Standard error envelope returned by flow endpoints. For 400 (bad request) and 422 (validation failure), `details[]` carries field-level error information.",
    "additionalProperties": true,
    "example": {
      "code": "INVALID_FLOW",
      "message": "Flow document failed validation.",
      "details": [
        {
          "path": "/nodes/2/inputs/queue",
          "code": "UNKNOWN_QUEUE",
          "message": "Queue 'Main_Support_Quueue' was not found in the project."
        }
      ]
    },
    "properties": {
      "code": {
        "type": "string",
        "description": "Stable, machine-readable error code.",
        "example": "INVALID_FLOW"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Flow document failed validation."
      },
      "details": {
        "type": "array",
        "description": "Per-issue error details. Populated for 400 and 422 responses.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      }
    },
    "$$ref": "#/components/schemas/FlowV2ErrorResponse"
  }
  ```
- **`422`** — Unprocessable Entity — flow document failed validation.
  ```json
  {
    "title": "FlowValidationResult",
    "type": "object",
    "description": "Result of validating a flow document.",
    "example": {
      "valid": false,
      "errors": [
        {
          "activityName": "start",
          "condition": "onTimeoutBOGUS",
          "from": "NewContact",
          "suggestion": "Use one of: out",
          "message": "Condition 'onTimeoutBOGUS' is not valid for activity 'start'.",
          "severity": "ERROR",
          "edge": "NewContact->WelcomeMessage(onTimeoutBOGUS)"
        }
      ],
      "warnings": [
        {
          "severity": "RECOMMENDATION",
          "code": "FC1007",
          "message": "Add descriptions for activities"
        }
      ],
      "summary": "1 error(s), 1 warning(s)."
    },
    "properties": {
      "valid": {
        "type": "boolean",
        "description": "True if the document passed validation."
      },
      "errors": {
        "type": "array",
        "description": "Blocking errors. Empty when `valid` is true.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      },
      "warnings": {
        "type": "array",
        "description": "Non-blocking warnings and recommendations.",
        "items": {
          "title": "FlowValidationWarning",
          "type": "object",
          "description": "A single non-blocking validation warning or recommendation against a flow document.",
          "properties": {
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "WARNING",
                "RECOMMENDATION"
              ],
              "example": "RECOMMENDATION"
            },
            "code": {
              "type": "string",
              "description": "Stable warning code.",
              "example": "FC1007"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the warning.",
              "example": "Add descriptions for activities"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationWarning"
        }
      },
      "summary": {
        "type": "string",
        "description": "Human-readable summary of the validation outcome.",
        "example": "Flow looks valid for import/save."
      }
    },
    "$$ref": "#/components/schemas/FlowV2ValidationResult"
  }
  ```
- **`429`** — Too Many Requests.

---

### 5.5 Flows: List Flows or Subflows

**Endpoint:** `GET /{orgId}/project/{projectId}/flows`

Returns a list of flows in response. Channel-based filtering can be applied with the `searchBy` query parameter (for example, `channelType|telephony`, `channelType|workItem`, `channelType|customMessaging`, `channelType|genericAction`). Channel visibility may be constrained by organization feature flags. If associatedChannels key is missing or empty, it will be treated as telephony flow.

Scope: `cjp:config_read`. Roles: [`Organizational Full Admin`, `Supervisor`, `Contact Center Service Admin`, `User Admin`]

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |
| `ids` | `query` | `array` | No | Filters results based on a comma-separated list of flow IDs. If provided, only flows with those IDs will be fetched in the response. |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `page` | `query` | `integer` | No | Defines the number of the displayed page. The page number starts from 0. |
| `partialNameSearch` | `query` | `string` | No | Performs a partial string match on the name of the flow. If the flow name contains the given string it will be fetched in the response. |
| `searchBy` | `query` | `string` | No | Filter expression in the format `<field>&#124;<value>`. Supports searching by `channelType` (for example, `channelType&#124;telephony`, `channelType&#124;workItem`, `channelType&#124;customMessaging`, `channelType&#124;genericAction`). |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `size` | `query` | `integer` | No | Defines the number of items to be displayed on a page. If the number specified is more than allowed max page size, the API will automatically adjust the page size to the max page size. |
| `includePagination` | `query` | `boolean` | No | If set to true then a different paginated response object containing the page metadata (currentPage, totalRecords, pageSize, totalPages) will be returned. The flow objects will be in an array named "data". |
| `isValidation` | `query` | `boolean` | No | If true, validates the existence of flows by ID regardless of the caller's RBAC access. Intended for internal Task Management use cases. |

#### Responses

- **`200`** — OK
  ```json
  {
    "type": "array",
    "items": {
      "title": "BasicFlow",
      "type": "object",
      "example": {
        "id": "65c28d9db2a2375974066579",
        "name": "TestFlow",
        "flowType": "FLOW",
        "status": "Draft",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "version": 1
      },
      "properties": {
        "associatedChannels": {
          "type": "array",
          "description": "Channels associated with the flow.",
          "items": {
            "title": "AssociatedChannelRes",
            "type": "object",
            "description": "Represents a channel associated with a flow version.",
            "properties": {
              "channelType": {
                "type": "string",
                "description": "Channel type associated with the flow version.",
                "example": "customMessaging"
              },
              "id": {
                "type": "string",
                "description": "Identifier of the associated channel.",
                "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
              },
              "name": {
                "type": "string",
                "description": "Display name of the associated channel.",
                "example": "Task Queue 1"
              }
            },
            "$$ref": "#/components/schemas/AssociatedChannelRes"
          },
          "example": [
            {
              "channelType": "customMessaging",
              "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
              "name": "Task Queue 1"
            }
          ]
        },
        "assignedRS": {
          "uniqueItems": true,
          "type": "array",
          "description": "Assigned Routing Strategy",
          "example": [
            "rs-id1"
          ],
          "items": {
            "type": "string"
          }
        },
        "createdBy": {
          "type": "string",
          "description": "Email of the account which created the flow",
          "example": "user@company.com"
        },
        "createdDate": {
          "type": "string",
          "description": "Date of creation of the flow",
          "example": "2024-02-07T14:10:50.663Z",
          "format": "date-time"
        },
        "description": {
          "type": "string",
          "description": "Description of the flow",
          "example": "This flow is updated with the 'Live' tag"
        },
        "flowType": {
          "type": "string",
          "description": "Flow Type (FLOW/SUBFLOW). Default value is FLOW",
          "example": "FLOW"
        },
        "id": {
          "type": "string",
          "description": "Flow/Subflow ID",
          "example": "65c28d9db2a2375974066579"
        },
        "lastModifiedBy": {
          "type": "string",
          "description": "Email of the account which modified the flow last",
          "example": "user@company.com"
        },
        "lastModifiedDate": {
          "type": "string",
          "description": "Date the flow object is last modified",
          "example": "2024-02-07T14:10:50.663Z",
          "format": "date-time"
        },
        "lockedAt": {
          "type": "string",
          "description": "Moment at which a user began editing the flow and locked the flow for everyone else",
          "example": "2024-02-07T14:10:50.663Z",
          "format": "date-time"
        },
        "lockedBy": {
          "type": "string",
          "description": "Email of the account which is currently editing the flow",
          "example": "user@company.com"
        },
        "name": {
          "type": "string",
          "description": "Name of the Flow",
          "example": "TestFlow"
        },
        "orgId": {
          "type": "string",
          "description": "Organization ID",
          "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
        },
        "status": {
          "type": "string",
          "description": "Indicates if this flow has ever been published - is one of 'Draft' or 'Published'",
          "example": "Draft"
        },
        "tagHistories": {
          "type": "object",
          "description": "Histories of the tags. Tracks how the tags have been assigned to versions chronologically",
          "additionalProperties": {
            "type": "array",
            "items": {
              "title": "FlowProgressionRes",
              "type": "object",
              "properties": {
                "forkFrom": {
                  "type": "string",
                  "description": "Previous Flow Version holding the tag",
                  "example": "65c28d9db2a2375974066579"
                },
                "fvId": {
                  "type": "string",
                  "description": "Flow Version object ID",
                  "example": "65c28d9db2a2375974066579"
                },
                "fvName": {
                  "type": "string",
                  "description": "Name of the Flow Version object",
                  "example": "TestFlow"
                }
              },
              "$$ref": "#/components/schemas/FlowProgressionRes"
            }
          },
          "example": {
            "Latest": [
              {
                "fvId": "63e3fcb0b57f601a2ad62db4",
                "fvName": "HttpTraceTest",
                "forkFrom": "63e3fcb0b57f601a2ad62db4"
              }
            ]
          }
        },
        "tags": {
          "type": "array",
          "description": "Tags used by the flow",
          "items": {
            "title": "FlowTagRes",
            "type": "object",
            "description": "Represents a tag",
            "properties": {
              "default": {
                "type": "boolean",
                "description": "Determines whether the tag is a default tag",
                "example": false
              },
              "displayName": {
                "type": "string",
                "description": "Display name of the tag. It is one of 'Live', 'Test', 'Dev', 'Latest'",
                "example": "Live"
              },
              "flowVersionId": {
                "type": "string",
                "description": "Flow Version object ID to with which the tag is currently associated.",
                "example": "65c28d9db2a2375974066579"
              },
              "id": {
                "type": "string",
                "description": "Identifier of the tag. It is one of 'Live', 'Test', 'Dev', 'Latest",
                "example": "Live"
              },
              "versionNumber": {
                "type": "integer",
                "description": "Associated Flow Version object's version number",
                "format": "int32",
                "example": 1
              }
            },
            "$$ref": "#/components/schemas/FlowTagRes"
          }
        },
        "version": {
          "type": "integer",
          "description": "Version Number",
          "format": "int32",
          "example": 1
        }
      },
      "$$ref": "#/components/schemas/BasicFlow"
    },
    "example": [
      {
        "id": "65c28d9db2a2375974066579",
        "name": "TestFlow",
        "flowType": "FLOW",
        "status": "Draft",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "version": 1
      }
    ]
  }
  ```
- **`400`** — Bad request
- **`401`** — Unauthorized
- **`403`** — Forbidden
- **`404`** — Not Found
- **`500`** — Internal Server Error

---

### 5.6 Flows: Lock a Flow or Subflow

**Endpoint:** `POST /{orgId}/project/{projectId}/flows/{flowId}:lock`

Lock a flow to prevent concurrent edits by other users. Locks expire after 15 minutes of inactivity.

Scope: `cjp:config_write`. Roles: [`Organizational Full Admin`, `Contact Center Service Admin`]

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `flowId` | `path` | `string` | Yes | Flow ID. |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Responses

- **`200`** — Lock confirmation with expiry information.
  ```json
  {
    "title": "FlowLockResponse",
    "type": "string",
    "description": "Lock/unlock acknowledgement. Returns the literal JSON string \"OK\" on success. Locks auto-expire after 15 minutes of inactivity.",
    "example": "OK",
    "$$ref": "#/components/schemas/FlowLockResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`409`** — Conflict — the flow is already locked by another user.
- **`429`** — Too Many Requests.

---

### 5.7 Flows: Patch a Flow or Subflow Draft

**Endpoint:** `PATCH /{orgId}/project/{projectId}/v2/flows/{flowId}`

Apply partial updates to an existing flow/subflow draft without replacing the entire document. The patch body is a Patch Draft Contract — server-side merge, idempotent, and re-validated after the merge. The patch is rejected if the merged document fails validation, so the draft is never left in a broken state. The body may also include top-level overrides such as `name` and `description`. Submitted `associatedChannels` values are not persisted on patch; the draft preserves the existing stored channel metadata.

Pass `expectedVersion` as a query parameter to enable optimistic locking; the request fails with `409 Conflict` if the server-side version does not match. Omit `expectedVersion` to skip the check.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `flowId` | `path` | `string` | Yes | Flow ID. |
| `expectedVersion` | `query` | `integer` | No | Expected current draft version for optimistic locking. The request fails with 409 Conflict if the server-side version does not match. Omit to skip the check. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Request Body Schema

Patch Draft Contract document.

```json
{
  "title": "PatchDraftContract",
  "type": "object",
  "description": "Structured patch applied to a flow draft. Server-side merge, idempotent, and re-validated after the merge \u2014 the patch is rejected if the merged document fails validation.",
  "properties": {
    "upsert_nodes": {
      "type": "array",
      "description": "Nodes to insert or replace. Matched by `name`. If a node with the same name exists, it is fully replaced; otherwise a new node is created.",
      "items": {
        "type": "object",
        "additionalProperties": true
      }
    },
    "upsert_edges": {
      "type": "array",
      "description": "Edges to insert or replace, matched by `id`.",
      "items": {
        "type": "object",
        "additionalProperties": true
      }
    },
    "remove_node_names": {
      "type": "array",
      "description": "Names of nodes to remove. Edges referencing a removed node must also be removed in the same patch, or the merged document will fail validation.",
      "items": {
        "type": "string"
      }
    },
    "remove_edge_keys": {
      "type": "array",
      "description": "Identifiers of edges to remove.",
      "items": {
        "type": "string"
      }
    }
  },
  "example": {
    "upsert_nodes": [
      {
        "id": "node-welcome",
        "name": "WelcomeMessage",
        "activityType": "action",
        "properties": {
          "activityName": "play-message",
          "prompt": {
            "promptType": "text",
            "text": "Thanks for calling. Please hold.",
            "textType": "text"
          }
        }
      }
    ],
    "upsert_edges": [
      {
        "id": "edge-1",
        "from": "NewContact",
        "to": "WelcomeMessage",
        "condition": "out",
        "properties": {}
      }
    ],
    "remove_node_names": [],
    "remove_edge_keys": []
  },
  "$$ref": "#/components/schemas/PatchDraftContract"
}
```

#### Responses

- **`200`** — Updated flow metadata, including the new `version`.
  ```json
  {
    "title": "FlowMetadata",
    "type": "object",
    "description": "Result envelope returned for a flow on import, save draft, and patch draft. The persisted flow document is returned under `flow` (the server-assigned flow ID is `flow.id`), alongside any preflight warnings raised during the operation.",
    "additionalProperties": true,
    "properties": {
      "flow": {
        "title": "FlowSummary",
        "type": "object",
        "description": "The persisted flow document, including the server-assigned `id`.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Server-assigned flow ID.",
            "example": "661c7bc712eaf357de7e4aeb"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID that owns the flow.",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "version": {
            "type": "integer",
            "format": "int64",
            "description": "Current version number of the flow document.",
            "example": 0
          },
          "flowType": {
            "type": "string",
            "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
            "enum": [
              "FLOW",
              "SUBFLOW"
            ],
            "example": "FLOW"
          },
          "name": {
            "type": "string",
            "description": "Flow name.",
            "example": "SamplePlayMessageFlow"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the flow.",
            "example": "Minimal sample flow: greet the caller, then disconnect"
          },
          "status": {
            "type": "string",
            "description": "Lifecycle state. One of `Draft` or `Published`.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Draft"
          },
          "createdBy": {
            "type": "string",
            "description": "User ID that created the flow.",
            "example": "user@example.com"
          },
          "associatedChannels": {
            "type": "array",
            "description": "Channels associated with the flow. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
            "items": {
              "title": "FlowAssociatedChannel",
              "type": "object",
              "description": "Represents a channel associated with a Flow document.",
              "required": [
                "channelType"
              ],
              "properties": {
                "channelType": {
                  "type": "string",
                  "minLength": 1,
                  "description": "Required non-empty channel type associated with the flow document.",
                  "example": "customMessaging"
                },
                "id": {
                  "type": "string",
                  "description": "Identifier of the associated channel. For non-telephony channels, provide the channel identifier expected by the referenced activities.",
                  "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
                },
                "name": {
                  "type": "string",
                  "description": "Display name of the associated channel. For non-telephony channels, provide the matching channel name used by the referenced activities.",
                  "example": "Task Queue 1"
                }
              },
              "$$ref": "#/components/schemas/FlowV2AssociatedChannel"
            },
            "example": [
              {
                "channelType": "customMessaging",
                "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
                "name": "Task Queue 1"
              }
            ]
          },
          "createdDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the flow was first created.",
            "example": "2026-01-15T09:12:00.000Z"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "User ID that last modified the flow.",
            "example": "user@example.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the flow was last modified.",
            "example": "2026-05-20T14:30:00.000Z"
          }
        },
        "example": {
          "id": "661c7bc712eaf357de7e4aeb",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "version": 0,
          "flowType": "FLOW",
          "name": "SamplePlayMessageFlow",
          "description": "Minimal sample flow: greet the caller, then disconnect",
          "status": "Draft",
          "createdBy": "user@example.com",
          "createdDate": "2026-01-15T09:12:00.000Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-20T14:30:00.000Z"
        }
      },
      "preflightWarnings": {
        "type": "array",
        "description": "Non-blocking warnings raised while persisting the flow (for example, references that resolve but are flagged for review). Empty when there are none.",
        "items": {
          "type": "object",
          "additionalProperties": true
        },
        "example": []
      },
      "preflightWarningsCount": {
        "type": "integer",
        "format": "int32",
        "description": "Number of entries in `preflightWarnings`.",
        "example": 0
      }
    },
    "example": {
      "flow": {
        "id": "661c7bc712eaf357de7e4aeb",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "version": 0,
        "flowType": "FLOW",
        "name": "SamplePlayMessageFlow",
        "description": "Minimal sample flow: greet the caller, then disconnect",
        "status": "Draft",
        "createdBy": "user@example.com",
        "createdDate": "2026-01-15T09:12:00.000Z",
        "lastModifiedBy": "user@example.com",
        "lastModifiedDate": "2026-05-20T14:30:00.000Z"
      },
      "preflightWarnings": [],
      "preflightWarningsCount": 0
    },
    "$$ref": "#/components/schemas/FlowV2Metadata"
  }
  ```
- **`400`** — Bad Request.
  ```json
  {
    "title": "FlowErrorResponse",
    "type": "object",
    "description": "Standard error envelope returned by flow endpoints. For 400 (bad request) and 422 (validation failure), `details[]` carries field-level error information.",
    "additionalProperties": true,
    "example": {
      "code": "INVALID_FLOW",
      "message": "Flow document failed validation.",
      "details": [
        {
          "path": "/nodes/2/inputs/queue",
          "code": "UNKNOWN_QUEUE",
          "message": "Queue 'Main_Support_Quueue' was not found in the project."
        }
      ]
    },
    "properties": {
      "code": {
        "type": "string",
        "description": "Stable, machine-readable error code.",
        "example": "INVALID_FLOW"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Flow document failed validation."
      },
      "details": {
        "type": "array",
        "description": "Per-issue error details. Populated for 400 and 422 responses.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      }
    },
    "$$ref": "#/components/schemas/FlowV2ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`409`** — Conflict — `expectedVersion` does not match the current draft version.
- **`422`** — Unprocessable Entity — merged flow document failed validation.
  ```json
  {
    "title": "FlowValidationResult",
    "type": "object",
    "description": "Result of validating a flow document.",
    "example": {
      "valid": false,
      "errors": [
        {
          "activityName": "start",
          "condition": "onTimeoutBOGUS",
          "from": "NewContact",
          "suggestion": "Use one of: out",
          "message": "Condition 'onTimeoutBOGUS' is not valid for activity 'start'.",
          "severity": "ERROR",
          "edge": "NewContact->WelcomeMessage(onTimeoutBOGUS)"
        }
      ],
      "warnings": [
        {
          "severity": "RECOMMENDATION",
          "code": "FC1007",
          "message": "Add descriptions for activities"
        }
      ],
      "summary": "1 error(s), 1 warning(s)."
    },
    "properties": {
      "valid": {
        "type": "boolean",
        "description": "True if the document passed validation."
      },
      "errors": {
        "type": "array",
        "description": "Blocking errors. Empty when `valid` is true.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      },
      "warnings": {
        "type": "array",
        "description": "Non-blocking warnings and recommendations.",
        "items": {
          "title": "FlowValidationWarning",
          "type": "object",
          "description": "A single non-blocking validation warning or recommendation against a flow document.",
          "properties": {
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "WARNING",
                "RECOMMENDATION"
              ],
              "example": "RECOMMENDATION"
            },
            "code": {
              "type": "string",
              "description": "Stable warning code.",
              "example": "FC1007"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the warning.",
              "example": "Add descriptions for activities"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationWarning"
        }
      },
      "summary": {
        "type": "string",
        "description": "Human-readable summary of the validation outcome.",
        "example": "Flow looks valid for import/save."
      }
    },
    "$$ref": "#/components/schemas/FlowV2ValidationResult"
  }
  ```
- **`429`** — Too Many Requests.

---

### 5.8 Flows: Publish a Flow or Subflow

**Endpoint:** `POST /{orgId}/project/{projectId}/flows/{flowId}:publish`

Returns the published flow in response.

The Publish API validates the basic structure of the flows. We recommend manually verifying the published flows before proceeding with live traffic.

Scope: `cjp:config_write`. Roles: [`Organizational Full Admin`, `Supervisor`, `Contact Center Service Admin`, `User Admin`]

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `flowId` | `path` | `string` | Yes | ID of the flow/subflow to publish. |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `TrackingId` | `header` | `string` | No | ID for tracking. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Request Body Schema

```json
{
  "title": "PublishParameters",
  "type": "object",
  "description": "Metadata for the published version.",
  "properties": {
    "comment": {
      "type": "string",
      "description": "A comment to provide context on publishing the flow.",
      "example": "Publishing the latest version"
    },
    "tagIds": {
      "type": "array",
      "description": "Tag IDs appropriate to this version. It must be one of 'Live', 'Test', 'Dev', 'Latest.",
      "example": [
        "Live"
      ],
      "items": {
        "type": "string"
      }
    }
  },
  "$$ref": "#/components/schemas/PublishParameters"
}
```

#### Responses

- **`200`** — OK
  ```json
  {
    "title": "FlowRes",
    "type": "object",
    "example": {
      "id": "65c28d9db2a2375974066579",
      "projectId": "5e5c9ad6d61f870d6d778c1b",
      "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
      "flowType": "FLOW",
      "status": "Draft",
      "version": 1
    },
    "properties": {
      "associatedChannels": {
        "type": "array",
        "description": "Channels associated with the flow. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
        "items": {
          "title": "AssociatedChannelRes",
          "type": "object",
          "description": "Represents a channel associated with a flow version.",
          "properties": {
            "channelType": {
              "type": "string",
              "description": "Channel type associated with the flow version.",
              "example": "customMessaging"
            },
            "id": {
              "type": "string",
              "description": "Identifier of the associated channel.",
              "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
            },
            "name": {
              "type": "string",
              "description": "Display name of the associated channel.",
              "example": "Task Queue 1"
            }
          },
          "$$ref": "#/components/schemas/AssociatedChannelRes"
        },
        "example": [
          {
            "channelType": "customMessaging",
            "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
            "name": "Task Queue 1"
          }
        ]
      },
      "assignedRS": {
        "uniqueItems": true,
        "type": "array",
        "description": "Assigned Routing Strategy.",
        "example": [
          "RS1",
          "RS2"
        ],
        "items": {
          "type": "string"
        }
      },
      "createdBy": {
        "type": "string",
        "description": "Email of the account which created the flow.",
        "example": "user@company.com"
      },
      "createdDate": {
        "type": "string",
        "description": "Date of creation of the flow.",
        "format": "date-time",
        "example": "2024-02-07T14:10:50.663Z"
      },
      "draftVersion": {
        "title": "FlowVersionRes",
        "type": "object",
        "description": "Represents a specific version of a flow or subflow, including diagram, process, variables, and validation details.",
        "example": {
          "id": "65c28d9db2a2375974066579",
          "flowId": "661c7bc712eaf357de7e4aeb",
          "name": "TestFlow",
          "flowType": "FLOW",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "version": 1,
          "validating": false
        },
        "properties": {
          "associatedChannels": {
            "type": "array",
            "description": "Channels associated with the flow version. Export and import payloads preserve this metadata so channel-specific activities, such as custom messaging activities, can be validated and resolved correctly. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
            "items": {
              "title": "AssociatedChannelRes",
              "type": "object",
              "description": "Represents a channel associated with a flow version.",
              "properties": {
                "channelType": {
                  "type": "string",
                  "description": "Channel type associated with the flow version.",
                  "example": "customMessaging"
                },
                "id": {
                  "type": "string",
                  "description": "Identifier of the associated channel.",
                  "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
                },
                "name": {
                  "type": "string",
                  "description": "Display name of the associated channel.",
                  "example": "Task Queue 1"
                }
              },
              "$$ref": "#/components/schemas/AssociatedChannelRes"
            },
            "example": [
              {
                "channelType": "customMessaging",
                "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
                "name": "Task Queue 1"
              }
            ]
          },
          "comment": {
            "type": "string",
            "description": "Publish note",
            "example": "This flow version has the Set-Variable activity"
          },
          "createdBy": {
            "type": "string",
            "description": "Email of the account which created the flow version",
            "example": "user@company.com"
          },
          "createdDate": {
            "type": "string",
            "description": "Date of creation of the version object",
            "example": "2024-02-07T14:10:50.663Z",
            "format": "date-time"
          },
          "description": {
            "type": "string",
            "description": "Description of the Flow Version",
            "example": "This flow version has the 'Live' tag"
          },
          "diagram": {
            "title": "DiagramRes",
            "type": "object",
            "description": "Represents the visual graph metadata for a flow, including widgets and additional diagram properties.",
            "example": {
              "properties": {
                "activityId": "http-request-v2"
              },
              "widgets": {
                "493751c9-7b87-4e93-9999-084f89f9e17b": {
                  "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                  "type": "start",
                  "widgetType": "activity",
                  "label": "New Activity Widget in Diagram"
                }
              }
            },
            "properties": {
              "properties": {
                "type": "object",
                "description": "Additional properties are listed here",
                "properties": {},
                "example": {
                  "activityId": "http-request-v2"
                }
              },
              "widgets": {
                "type": "object",
                "additionalProperties": {
                  "title": "Widget",
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "Widget ID of the entity",
                      "example": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b"
                    },
                    "type": {
                      "type": "string",
                      "description": "Type of the widget. One of 'start', 'action', and 'end'",
                      "example": "start"
                    },
                    "label": {
                      "type": "string",
                      "description": "Label of the widget",
                      "example": "New Activity Widget in Diagram"
                    },
                    "widgetType": {
                      "type": "string",
                      "description": "Either 'activity' or 'link'",
                      "example": "activity"
                    }
                  },
                  "$$ref": "#/components/schemas/Widget"
                },
                "description": "Holds the activities and links",
                "example": {
                  "493751c9-7b87-4e93-9999-084f89f9e17b": {
                    "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                    "type": "start",
                    "widgetType": "activity",
                    "label": "New Activity Widget in Diagram"
                  }
                }
              }
            },
            "$$ref": "#/components/schemas/DiagramRes"
          },
          "eventFlows": {
            "title": "EventDiagramRes",
            "type": "object",
            "description": "Represents event-specific flow diagrams and global event mappings for a flow version.",
            "example": {
              "eventsMap": {
                "GLOBAL_EVENTS": {
                  "id": "GLOBAL_EVENTS",
                  "name": "name",
                  "description": "description"
                }
              },
              "properties": {
                "offsetX": "0"
              }
            },
            "properties": {
              "eventsMap": {
                "type": "object",
                "additionalProperties": {
                  "title": "EventFlowRes",
                  "type": "object",
                  "properties": {
                    "description": {
                      "type": "string",
                      "description": "Description of the event pane",
                      "example": "description"
                    },
                    "diagram": {
                      "title": "DiagramRes",
                      "type": "object",
                      "description": "Represents the visual graph metadata for a flow, including widgets and additional diagram properties.",
                      "example": {
                        "properties": {
                          "activityId": "http-request-v2"
                        },
                        "widgets": {
                          "493751c9-7b87-4e93-9999-084f89f9e17b": {
                            "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                            "type": "start",
                            "widgetType": "activity",
                            "label": "New Activity Widget in Diagram"
                          }
                        }
                      },
                      "properties": {
                        "properties": {
                          "type": "object",
                          "description": "Additional properties are listed here",
                          "properties": {},
                          "example": {
                            "activityId": "http-request-v2"
                          }
                        },
                        "widgets": {
                          "type": "object",
                          "additionalProperties": {
                            "title": "Widget",
                            "type": "object",
                            "properties": {
                              "id": {
                                "type": "string",
                                "description": "Widget ID of the entity",
                                "example": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b"
                              },
                              "type": {
                                "type": "string",
                                "description": "Type of the widget. One of 'start', 'action', and 'end'",
                                "example": "start"
                              },
                              "label": {
                                "type": "string",
                                "description": "Label of the widget",
                                "example": "New Activity Widget in Diagram"
                              },
                              "widgetType": {
                                "type": "string",
                                "description": "Either 'activity' or 'link'",
                                "example": "activity"
                              }
                            },
                            "$$ref": "#/components/schemas/Widget"
                          },
                          "description": "Holds the activities and links",
                          "example": {
                            "493751c9-7b87-4e93-9999-084f89f9e17b": {
                              "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                              "type": "start",
                              "widgetType": "activity",
                              "label": "New Activity Widget in Diagram"
                            }
                          }
                        }
                      },
                      "$$ref": "#/components/schemas/DiagramRes"
                    },
                    "id": {
                      "type": "string",
                      "description": "Identifier of the event pane",
                      "example": "GLOBAL_EVENTS"
                    },
                    "name": {
                      "type": "string",
                      "description": "Name of the event pane",
                      "example": "name"
                    },
                    "onEvents": {
                      "type": "object",
                      "additionalProperties": {
                        "type": "string",
                        "description": "Holds event IDs",
                        "example": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                      },
                      "description": "List of events to which the flow version subscribes",
                      "example": {
                        "GlobalErrorHandling": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                      }
                    },
                    "process": {
                      "title": "ProcRes",
                      "type": "object",
                      "description": "Represents the executable process graph for a flow version, including activities and links.",
                      "example": {
                        "activities": {
                          "493751c9-7b87-4e93-9999-084f89f9e17b": {
                            "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                            "name": "NewPhoneContact",
                            "group": "start"
                          }
                        },
                        "links": [
                          {
                            "id": "dea7d650-9734-4fa3-bfc9-2c669415c9e3",
                            "sourceActivityId": "1330315f-7012-479a-8126-c767258004e6",
                            "targetActivityId": "22a8930c-0770-4ab9-8e29-3a5ff1000e81",
                            "conditionExpr": "out"
                          }
                        ]
                      },
                      "properties": {
                        "activities": {
                          "type": "object",
                          "additionalProperties": {
                            "title": "ActivityRes",
                            "type": "object",
                            "properties": {
                              "group": {
                                "type": "string",
                                "description": "Group of the activity. It is one of 'start', 'action', 'event', and 'end'.",
                                "example": "start"
                              },
                              "id": {
                                "type": "string",
                                "description": "Activity ID",
                                "example": "9813529a-b01a-4eee-a79c-5016f7b0c772"
                              },
                              "name": {
                                "type": "string",
                                "description": "Activity label",
                                "example": "NewPhoneContact"
                              },
                              "properties": {
                                "type": "object",
                                "properties": {},
                                "description": "Additional properties are stored here",
                                "example": {
                                  "displayName": "NewPhoneContact"
                                }
                              }
                            },
                            "$$ref": "#/components/schemas/ActivityRes"
                          },
                          "description": "Stores list of activities/events",
                          "example": {
                            "493751c9-7b87-4e93-9999-084f89f9e17b": {
                              "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                              "name": "NewPhoneContact",
                              "group": "start",
                              "properties": {
                                "name": "NewPhoneContact",
                                "event": "NewPhoneContact",
                                "activityId": "start"
                              }
                            }
                          }
                        },
                        "links": {
                          "type": "array",
                          "description": "Stores list of links",
                          "items": {
                            "title": "LinkRes",
                            "type": "object",
                            "properties": {
                              "conditionExpr": {
                                "type": "string",
                                "description": "Condition expression. It is one of 'out', and 'default'",
                                "example": "out"
                              },
                              "id": {
                                "type": "string",
                                "description": "Link ID",
                                "example": "dea7d650-9734-4fa3-bfc9-2c669415c9e3"
                              },
                              "properties": {
                                "type": "object",
                                "properties": {},
                                "description": "Additional properties are stored here",
                                "example": {
                                  "value": "out"
                                }
                              },
                              "sourceActivityId": {
                                "type": "string",
                                "description": "Activity from which the link originates",
                                "example": "1330315f-7012-479a-8126-c767258004e6"
                              },
                              "targetActivityId": {
                                "type": "string",
                                "description": "Activity to which the link connects",
                                "example": "22a8930c-0770-4ab9-8e29-3a5ff1000e81"
                              }
                            },
                            "$$ref": "#/components/schemas/LinkRes"
                          }
                        }
                      },
                      "$$ref": "#/components/schemas/ProcRes"
                    }
                  },
                  "$$ref": "#/components/schemas/EventFlowRes"
                },
                "description": "Holds global events",
                "example": {
                  "GLOBAL_EVENTS": {
                    "id": "GLOBAL_EVENTS",
                    "name": "name",
                    "description": "description",
                    "process": {
                      "activities": {
                        "13ae6d9e-e607-4e43-aab7-a1af579953a7": {
                          "id": "13ae6d9e-e607-4e43-aab7-a1af579953a7",
                          "name": "GlobalErrorHandling",
                          "group": "event",
                          "properties": {
                            "displayName": "OnGlobalError",
                            "name": "GlobalErrorHandling",
                            "event": "OnGlobalError"
                          }
                        }
                      },
                      "links": [
                        {
                          "id": "db8170a0-ab4f-4415-8a3b-4561807a5287",
                          "sourceActivityId": "493751c9-7b87-4e93-9999-084f89f9e17b",
                          "targetActivityId": "e1e7266d-699b-4420-8ba1-109d5d97f144",
                          "conditionExpr": "out",
                          "properties": {
                            "value": "out"
                          }
                        }
                      ]
                    },
                    "onEvents": {
                      "GlobalErrorHandling": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                    },
                    "diagram": {
                      "widgets": {
                        "13ae6d9e-e607-4e43-aab7-a1af579953a7": {
                          "id": "14fd05ea-62f8-4003-8ad4-9599b8434dd7",
                          "type": "event",
                          "widgetType": "activity",
                          "label": "New Activity Widget in Diagram"
                        }
                      }
                    }
                  }
                }
              },
              "properties": {
                "type": "object",
                "properties": {},
                "description": "Holds information on additional properties",
                "example": {
                  "offsetX": "0"
                }
              }
            },
            "$$ref": "#/components/schemas/EventDiagramRes"
          },
          "flowId": {
            "type": "string",
            "description": "Flow/Subflow ID to which the version belongs",
            "example": "661c7bc712eaf357de7e4aeb"
          },
          "flowType": {
            "type": "string",
            "description": "Flow Type (FLOW/SUBFLOW). Default value is FLOW",
            "example": "FLOW"
          },
          "id": {
            "type": "string",
            "description": "Version object ID",
            "example": "65c28d9db2a2375974066579"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "Email of the account which modified the flow version last",
            "example": "user@company.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "description": "Date the version object is last modified",
            "example": "2024-02-07T14:10:50.663Z",
            "format": "date-time"
          },
          "name": {
            "type": "string",
            "description": "Name of the Flow Version",
            "example": "TestFlow"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "persist": {
            "type": "boolean",
            "description": "Determines whether the version object needs to be persisted in the DB",
            "example": true
          },
          "process": {
            "title": "ProcRes",
            "type": "object",
            "description": "Represents the executable process graph for a flow version, including activities and links.",
            "example": {
              "activities": {
                "493751c9-7b87-4e93-9999-084f89f9e17b": {
                  "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                  "name": "NewPhoneContact",
                  "group": "start"
                }
              },
              "links": [
                {
                  "id": "dea7d650-9734-4fa3-bfc9-2c669415c9e3",
                  "sourceActivityId": "1330315f-7012-479a-8126-c767258004e6",
                  "targetActivityId": "22a8930c-0770-4ab9-8e29-3a5ff1000e81",
                  "conditionExpr": "out"
                }
              ]
            },
            "properties": {
              "activities": {
                "type": "object",
                "additionalProperties": {
                  "title": "ActivityRes",
                  "type": "object",
                  "properties": {
                    "group": {
                      "type": "string",
                      "description": "Group of the activity. It is one of 'start', 'action', 'event', and 'end'.",
                      "example": "start"
                    },
                    "id": {
                      "type": "string",
                      "description": "Activity ID",
                      "example": "9813529a-b01a-4eee-a79c-5016f7b0c772"
                    },
                    "name": {
                      "type": "string",
                      "description": "Activity label",
                      "example": "NewPhoneContact"
                    },
                    "properties": {
                      "type": "object",
                      "properties": {},
                      "description": "Additional properties are stored here",
                      "example": {
                        "displayName": "NewPhoneContact"
                      }
                    }
                  },
                  "$$ref": "#/components/schemas/ActivityRes"
                },
                "description": "Stores list of activities/events",
                "example": {
                  "493751c9-7b87-4e93-9999-084f89f9e17b": {
                    "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                    "name": "NewPhoneContact",
                    "group": "start",
                    "properties": {
                      "name": "NewPhoneContact",
                      "event": "NewPhoneContact",
                      "activityId": "start"
                    }
                  }
                }
              },
              "links": {
                "type": "array",
                "description": "Stores list of links",
                "items": {
                  "title": "LinkRes",
                  "type": "object",
                  "properties": {
                    "conditionExpr": {
                      "type": "string",
                      "description": "Condition expression. It is one of 'out', and 'default'",
                      "example": "out"
                    },
                    "id": {
                      "type": "string",
                      "description": "Link ID",
                      "example": "dea7d650-9734-4fa3-bfc9-2c669415c9e3"
                    },
                    "properties": {
                      "type": "object",
                      "properties": {},
                      "description": "Additional properties are stored here",
                      "example": {
                        "value": "out"
                      }
                    },
                    "sourceActivityId": {
                      "type": "string",
                      "description": "Activity from which the link originates",
                      "example": "1330315f-7012-479a-8126-c767258004e6"
                    },
                    "targetActivityId": {
                      "type": "string",
                      "description": "Activity to which the link connects",
                      "example": "22a8930c-0770-4ab9-8e29-3a5ff1000e81"
                    }
                  },
                  "$$ref": "#/components/schemas/LinkRes"
                }
              }
            },
            "$$ref": "#/components/schemas/ProcRes"
          },
          "runtimeVariables": {
            "type": "array",
            "description": "Output variables of the activities configured in the flow",
            "example": [
              {
                "name": "NewPhoneContact.ANI",
                "type": "string",
                "path": "",
                "source": "Event",
                "activityName": "ANI",
                "displayName": "",
                "uiVisible": true,
                "description": ""
              }
            ],
            "items": {
              "title": "UiRuntimeVariableRes",
              "type": "object",
              "properties": {
                "activityName": {
                  "type": "string",
                  "description": "Name of the activity",
                  "example": "http-request-v2"
                },
                "description": {
                  "type": "string",
                  "description": "Determines whether the variable needs to be visible on the UI",
                  "example": "HTTPRequest_7sz"
                },
                "displayName": {
                  "type": "string",
                  "description": "Display name of the activity",
                  "example": "HTTPRequest_7sz"
                },
                "isSecure": {
                  "type": "boolean",
                  "description": "Determines whether a variable is marked sensitive",
                  "example": false
                },
                "name": {
                  "type": "string",
                  "description": "Name of the runtime variable",
                  "example": "NewPhoneContact.ANI"
                },
                "path": {
                  "type": "string",
                  "description": "Path of the runtime variable",
                  "example": "HTTPRequest_7sz.httpResponseBody"
                },
                "source": {
                  "type": "string",
                  "description": "Source of the runtime variable. Either 'Event' or 'Activity'",
                  "example": "Activity"
                },
                "type": {
                  "type": "string",
                  "description": "Data type of the runtime variable",
                  "example": "string"
                },
                "uiVisible": {
                  "type": "boolean",
                  "description": "Determines whether the variable needs to be visible on the UI",
                  "example": false
                }
              },
              "$$ref": "#/components/schemas/UiRuntimeVariableRes"
            }
          },
          "settings": {
            "type": "array",
            "description": "Settings for the flow version",
            "example": [
              {
                "name": "showActivityWait",
                "value": "true"
              },
              {
                "`type`": "BOOLEAN",
                "group": "activityWait"
              },
              {
                "name": "delayTime",
                "value": "2000"
              },
              {
                "`type`": "INTEGER",
                "group": "activityWait"
              }
            ],
            "items": {
              "title": "FlowVersionSettingRes",
              "type": "object",
              "properties": {
                "group": {
                  "type": "string",
                  "description": "The group the setting belongs to.",
                  "example": "activityWait"
                },
                "name": {
                  "type": "string",
                  "description": "The name of the flow version setting",
                  "example": "delayTime"
                },
                "type": {
                  "type": "string",
                  "description": "The setting type.",
                  "example": "INTEGER"
                },
                "value": {
                  "type": "string",
                  "description": "The setting value.",
                  "example": "2000"
                }
              },
              "$$ref": "#/components/schemas/FlowVersionSettingRes"
            }
          },
          "validating": {
            "type": "boolean",
            "description": "Determines whether the version object needs to be validated",
            "example": false
          },
          "validationResults": {
            "type": "array",
            "description": "Validation errors are stored here",
            "items": {
              "title": "ValidationResultRes",
              "type": "object",
              "properties": {
                "activityId": {
                  "type": "string",
                  "description": "Activity identifier",
                  "example": "e0d7128e-0f80-46c8-9554-9a9ae4dd9e7b"
                },
                "activityLabel": {
                  "type": "string",
                  "description": "Activity label",
                  "example": "PlayMessage_ysg"
                },
                "code": {
                  "type": "string",
                  "description": "Error code",
                  "example": "FC1015"
                },
                "docLink": {
                  "type": "string",
                  "description": "Document link",
                  "example": "https://help.webex.com/en-us/article/n5595zd/Webex-Contact-Center-Setup-and-Administration-Guide"
                },
                "message": {
                  "type": "string",
                  "description": "Error message to be displayed on the UI",
                  "example": "Add descriptions for activities"
                },
                "severity": {
                  "type": "string",
                  "description": "Severity of the error. Either ERROR or RECOMMENDATION",
                  "example": "ERROR"
                }
              },
              "$$ref": "#/components/schemas/ValidationResultRes"
            }
          },
          "variableOrders": {
            "type": "object",
            "description": "Determines the order in which variables appear in the Agent's desktop",
            "additionalProperties": {
              "type": "array",
              "items": {
                "title": "VariableOrderRes",
                "type": "object",
                "properties": {
                  "name": {
                    "type": "string",
                    "description": "Name of the variable in the flow version object",
                    "example": "var1"
                  },
                  "variableSeq": {
                    "type": "string",
                    "description": "Sequence number of the variable",
                    "example": "1"
                  }
                },
                "$$ref": "#/components/schemas/VariableOrderRes"
              }
            },
            "example": {
              "pop-over": [
                {
                  "name": "ani",
                  "variableSeq": "0"
                }
              ]
            }
          },
          "variables": {
            "type": "array",
            "description": "Variables in the version object",
            "items": {
              "title": "FlowVariablesRes",
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Description for the variable",
                  "example": "var1 is meant for loop counter"
                },
                "desktopLabel": {
                  "type": "string",
                  "description": "Variable name shown on Agent Desktop",
                  "example": "var1"
                },
                "id": {
                  "type": "string",
                  "description": "Identifier for the variable",
                  "example": "04b302a9-6d92-4365-8902-9b04bc3bf5f9"
                },
                "isAgentEditable": {
                  "type": "boolean",
                  "description": "Determines whether is eligible for desktop agent to edit",
                  "example": false
                },
                "isCAD": {
                  "type": "boolean",
                  "description": "Determines whether variable is agent viewable",
                  "example": false
                },
                "isReportable": {
                  "type": "boolean",
                  "description": "Determines whether a variable is reportable",
                  "example": false
                },
                "isSecure": {
                  "type": "boolean",
                  "description": "Determines whether a variable is marked sensitive",
                  "example": false
                },
                "name": {
                  "type": "string",
                  "description": "Name of the variable",
                  "example": "var1"
                },
                "overwrite": {
                  "type": "boolean",
                  "description": "Determines whether a global variable has been overwritten",
                  "example": false
                },
                "source": {
                  "type": "string",
                  "description": "Source of the variable (GLOBAL, SUBFLOW_INPUT, SUBFLOW_OUTPUT, an empty string ). It's left empty for subflow local or flow variables",
                  "example": "GLOBAL"
                },
                "type": {
                  "type": "string",
                  "description": "Data type of the variable (STRING, INTEGER, DATETIME, DECIMAL, JSON, BOOLEAN)",
                  "example": "STRING"
                },
                "value": {
                  "type": "string",
                  "description": "Value of the variable",
                  "example": "hello world!"
                }
              },
              "$$ref": "#/components/schemas/FlowVariablesRes"
            }
          },
          "version": {
            "type": "integer",
            "description": "Version Number",
            "format": "int32",
            "example": 1
          }
        },
        "$$ref": "#/components/schemas/FlowVersionRes"
      },
      "flowType": {
        "type": "string",
        "description": "Either of 'FLOW' or 'SUBFLOW.",
        "example": "FLOW"
      },
      "flowVersions": {
        "type": "array",
        "description": "Published FlowVersions for this flow.",
        "example": [
          "65c28d9db2a2375974066579",
          "75974065c28d9db3665792a2"
        ],
        "items": {
          "type": "string",
          "description": "Flow Version object ID to with which the tag is currently associated.",
          "example": "65c28d9db2a2375974066579"
        }
      },
      "id": {
        "type": "string",
        "description": "Flow ID",
        "example": "65c28d9db2a2375974066579"
      },
      "lastModifiedBy": {
        "type": "string",
        "description": "Email of the account which modified the flow last.",
        "example": "user@company.com"
      },
      "lastModifiedDate": {
        "type": "string",
        "description": "Date the flow object is last modified.",
        "example": "2024-02-07T14:10:50.663Z",
        "format": "date-time"
      },
      "latestVersion": {
        "title": "FlowVersionRes",
        "type": "object",
        "description": "Represents a specific version of a flow or subflow, including diagram, process, variables, and validation details.",
        "example": {
          "id": "65c28d9db2a2375974066579",
          "flowId": "661c7bc712eaf357de7e4aeb",
          "name": "TestFlow",
          "flowType": "FLOW",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "version": 1,
          "validating": false
        },
        "properties": {
          "associatedChannels": {
            "type": "array",
            "description": "Channels associated with the flow version. Export and import payloads preserve this metadata so channel-specific activities, such as custom messaging activities, can be validated and resolved correctly. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
            "items": {
              "title": "AssociatedChannelRes",
              "type": "object",
              "description": "Represents a channel associated with a flow version.",
              "properties": {
                "channelType": {
                  "type": "string",
                  "description": "Channel type associated with the flow version.",
                  "example": "customMessaging"
                },
                "id": {
                  "type": "string",
                  "description": "Identifier of the associated channel.",
                  "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
                },
                "name": {
                  "type": "string",
                  "description": "Display name of the associated channel.",
                  "example": "Task Queue 1"
                }
              },
              "$$ref": "#/components/schemas/AssociatedChannelRes"
            },
            "example": [
              {
                "channelType": "customMessaging",
                "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
                "name": "Task Queue 1"
              }
            ]
          },
          "comment": {
            "type": "string",
            "description": "Publish note",
            "example": "This flow version has the Set-Variable activity"
          },
          "createdBy": {
            "type": "string",
            "description": "Email of the account which created the flow version",
            "example": "user@company.com"
          },
          "createdDate": {
            "type": "string",
            "description": "Date of creation of the version object",
            "example": "2024-02-07T14:10:50.663Z",
            "format": "date-time"
          },
          "description": {
            "type": "string",
            "description": "Description of the Flow Version",
            "example": "This flow version has the 'Live' tag"
          },
          "diagram": {
            "title": "DiagramRes",
            "type": "object",
            "description": "Represents the visual graph metadata for a flow, including widgets and additional diagram properties.",
            "example": {
              "properties": {
                "activityId": "http-request-v2"
              },
              "widgets": {
                "493751c9-7b87-4e93-9999-084f89f9e17b": {
                  "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                  "type": "start",
                  "widgetType": "activity",
                  "label": "New Activity Widget in Diagram"
                }
              }
            },
            "properties": {
              "properties": {
                "type": "object",
                "description": "Additional properties are listed here",
                "properties": {},
                "example": {
                  "activityId": "http-request-v2"
                }
              },
              "widgets": {
                "type": "object",
                "additionalProperties": {
                  "title": "Widget",
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "Widget ID of the entity",
                      "example": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b"
                    },
                    "type": {
                      "type": "string",
                      "description": "Type of the widget. One of 'start', 'action', and 'end'",
                      "example": "start"
                    },
                    "label": {
                      "type": "string",
                      "description": "Label of the widget",
                      "example": "New Activity Widget in Diagram"
                    },
                    "widgetType": {
                      "type": "string",
                      "description": "Either 'activity' or 'link'",
                      "example": "activity"
                    }
                  },
                  "$$ref": "#/components/schemas/Widget"
                },
                "description": "Holds the activities and links",
                "example": {
                  "493751c9-7b87-4e93-9999-084f89f9e17b": {
                    "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                    "type": "start",
                    "widgetType": "activity",
                    "label": "New Activity Widget in Diagram"
                  }
                }
              }
            },
            "$$ref": "#/components/schemas/DiagramRes"
          },
          "eventFlows": {
            "title": "EventDiagramRes",
            "type": "object",
            "description": "Represents event-specific flow diagrams and global event mappings for a flow version.",
            "example": {
              "eventsMap": {
                "GLOBAL_EVENTS": {
                  "id": "GLOBAL_EVENTS",
                  "name": "name",
                  "description": "description"
                }
              },
              "properties": {
                "offsetX": "0"
              }
            },
            "properties": {
              "eventsMap": {
                "type": "object",
                "additionalProperties": {
                  "title": "EventFlowRes",
                  "type": "object",
                  "properties": {
                    "description": {
                      "type": "string",
                      "description": "Description of the event pane",
                      "example": "description"
                    },
                    "diagram": {
                      "title": "DiagramRes",
                      "type": "object",
                      "description": "Represents the visual graph metadata for a flow, including widgets and additional diagram properties.",
                      "example": {
                        "properties": {
                          "activityId": "http-request-v2"
                        },
                        "widgets": {
                          "493751c9-7b87-4e93-9999-084f89f9e17b": {
                            "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                            "type": "start",
                            "widgetType": "activity",
                            "label": "New Activity Widget in Diagram"
                          }
                        }
                      },
                      "properties": {
                        "properties": {
                          "type": "object",
                          "description": "Additional properties are listed here",
                          "properties": {},
                          "example": {
                            "activityId": "http-request-v2"
                          }
                        },
                        "widgets": {
                          "type": "object",
                          "additionalProperties": {
                            "title": "Widget",
                            "type": "object",
                            "properties": {
                              "id": {
                                "type": "string",
                                "description": "Widget ID of the entity",
                                "example": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b"
                              },
                              "type": {
                                "type": "string",
                                "description": "Type of the widget. One of 'start', 'action', and 'end'",
                                "example": "start"
                              },
                              "label": {
                                "type": "string",
                                "description": "Label of the widget",
                                "example": "New Activity Widget in Diagram"
                              },
                              "widgetType": {
                                "type": "string",
                                "description": "Either 'activity' or 'link'",
                                "example": "activity"
                              }
                            },
                            "$$ref": "#/components/schemas/Widget"
                          },
                          "description": "Holds the activities and links",
                          "example": {
                            "493751c9-7b87-4e93-9999-084f89f9e17b": {
                              "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                              "type": "start",
                              "widgetType": "activity",
                              "label": "New Activity Widget in Diagram"
                            }
                          }
                        }
                      },
                      "$$ref": "#/components/schemas/DiagramRes"
                    },
                    "id": {
                      "type": "string",
                      "description": "Identifier of the event pane",
                      "example": "GLOBAL_EVENTS"
                    },
                    "name": {
                      "type": "string",
                      "description": "Name of the event pane",
                      "example": "name"
                    },
                    "onEvents": {
                      "type": "object",
                      "additionalProperties": {
                        "type": "string",
                        "description": "Holds event IDs",
                        "example": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                      },
                      "description": "List of events to which the flow version subscribes",
                      "example": {
                        "GlobalErrorHandling": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                      }
                    },
                    "process": {
                      "title": "ProcRes",
                      "type": "object",
                      "description": "Represents the executable process graph for a flow version, including activities and links.",
                      "example": {
                        "activities": {
                          "493751c9-7b87-4e93-9999-084f89f9e17b": {
                            "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                            "name": "NewPhoneContact",
                            "group": "start"
                          }
                        },
                        "links": [
                          {
                            "id": "dea7d650-9734-4fa3-bfc9-2c669415c9e3",
                            "sourceActivityId": "1330315f-7012-479a-8126-c767258004e6",
                            "targetActivityId": "22a8930c-0770-4ab9-8e29-3a5ff1000e81",
                            "conditionExpr": "out"
                          }
                        ]
                      },
                      "properties": {
                        "activities": {
                          "type": "object",
                          "additionalProperties": {
                            "title": "ActivityRes",
                            "type": "object",
                            "properties": {
                              "group": {
                                "type": "string",
                                "description": "Group of the activity. It is one of 'start', 'action', 'event', and 'end'.",
                                "example": "start"
                              },
                              "id": {
                                "type": "string",
                                "description": "Activity ID",
                                "example": "9813529a-b01a-4eee-a79c-5016f7b0c772"
                              },
                              "name": {
                                "type": "string",
                                "description": "Activity label",
                                "example": "NewPhoneContact"
                              },
                              "properties": {
                                "type": "object",
                                "properties": {},
                                "description": "Additional properties are stored here",
                                "example": {
                                  "displayName": "NewPhoneContact"
                                }
                              }
                            },
                            "$$ref": "#/components/schemas/ActivityRes"
                          },
                          "description": "Stores list of activities/events",
                          "example": {
                            "493751c9-7b87-4e93-9999-084f89f9e17b": {
                              "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                              "name": "NewPhoneContact",
                              "group": "start",
                              "properties": {
                                "name": "NewPhoneContact",
                                "event": "NewPhoneContact",
                                "activityId": "start"
                              }
                            }
                          }
                        },
                        "links": {
                          "type": "array",
                          "description": "Stores list of links",
                          "items": {
                            "title": "LinkRes",
                            "type": "object",
                            "properties": {
                              "conditionExpr": {
                                "type": "string",
                                "description": "Condition expression. It is one of 'out', and 'default'",
                                "example": "out"
                              },
                              "id": {
                                "type": "string",
                                "description": "Link ID",
                                "example": "dea7d650-9734-4fa3-bfc9-2c669415c9e3"
                              },
                              "properties": {
                                "type": "object",
                                "properties": {},
                                "description": "Additional properties are stored here",
                                "example": {
                                  "value": "out"
                                }
                              },
                              "sourceActivityId": {
                                "type": "string",
                                "description": "Activity from which the link originates",
                                "example": "1330315f-7012-479a-8126-c767258004e6"
                              },
                              "targetActivityId": {
                                "type": "string",
                                "description": "Activity to which the link connects",
                                "example": "22a8930c-0770-4ab9-8e29-3a5ff1000e81"
                              }
                            },
                            "$$ref": "#/components/schemas/LinkRes"
                          }
                        }
                      },
                      "$$ref": "#/components/schemas/ProcRes"
                    }
                  },
                  "$$ref": "#/components/schemas/EventFlowRes"
                },
                "description": "Holds global events",
                "example": {
                  "GLOBAL_EVENTS": {
                    "id": "GLOBAL_EVENTS",
                    "name": "name",
                    "description": "description",
                    "process": {
                      "activities": {
                        "13ae6d9e-e607-4e43-aab7-a1af579953a7": {
                          "id": "13ae6d9e-e607-4e43-aab7-a1af579953a7",
                          "name": "GlobalErrorHandling",
                          "group": "event",
                          "properties": {
                            "displayName": "OnGlobalError",
                            "name": "GlobalErrorHandling",
                            "event": "OnGlobalError"
                          }
                        }
                      },
                      "links": [
                        {
                          "id": "db8170a0-ab4f-4415-8a3b-4561807a5287",
                          "sourceActivityId": "493751c9-7b87-4e93-9999-084f89f9e17b",
                          "targetActivityId": "e1e7266d-699b-4420-8ba1-109d5d97f144",
                          "conditionExpr": "out",
                          "properties": {
                            "value": "out"
                          }
                        }
                      ]
                    },
                    "onEvents": {
                      "GlobalErrorHandling": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                    },
                    "diagram": {
                      "widgets": {
                        "13ae6d9e-e607-4e43-aab7-a1af579953a7": {
                          "id": "14fd05ea-62f8-4003-8ad4-9599b8434dd7",
                          "type": "event",
                          "widgetType": "activity",
                          "label": "New Activity Widget in Diagram"
                        }
                      }
                    }
                  }
                }
              },
              "properties": {
                "type": "object",
                "properties": {},
                "description": "Holds information on additional properties",
                "example": {
                  "offsetX": "0"
                }
              }
            },
            "$$ref": "#/components/schemas/EventDiagramRes"
          },
          "flowId": {
            "type": "string",
            "description": "Flow/Subflow ID to which the version belongs",
            "example": "661c7bc712eaf357de7e4aeb"
          },
          "flowType": {
            "type": "string",
            "description": "Flow Type (FLOW/SUBFLOW). Default value is FLOW",
            "example": "FLOW"
          },
          "id": {
            "type": "string",
            "description": "Version object ID",
            "example": "65c28d9db2a2375974066579"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "Email of the account which modified the flow version last",
            "example": "user@company.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "description": "Date the version object is last modified",
            "example": "2024-02-07T14:10:50.663Z",
            "format": "date-time"
          },
          "name": {
            "type": "string",
            "description": "Name of the Flow Version",
            "example": "TestFlow"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "persist": {
            "type": "boolean",
            "description": "Determines whether the version object needs to be persisted in the DB",
            "example": true
          },
          "process": {
            "title": "ProcRes",
            "type": "object",
            "description": "Represents the executable process graph for a flow version, including activities and links.",
            "example": {
              "activities": {
                "493751c9-7b87-4e93-9999-084f89f9e17b": {
                  "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                  "name": "NewPhoneContact",
                  "group": "start"
                }
              },
              "links": [
                {
                  "id": "dea7d650-9734-4fa3-bfc9-2c669415c9e3",
                  "sourceActivityId": "1330315f-7012-479a-8126-c767258004e6",
                  "targetActivityId": "22a8930c-0770-4ab9-8e29-3a5ff1000e81",
                  "conditionExpr": "out"
                }
              ]
            },
            "properties": {
              "activities": {
                "type": "object",
                "additionalProperties": {
                  "title": "ActivityRes",
                  "type": "object",
                  "properties": {
                    "group": {
                      "type": "string",
                      "description": "Group of the activity. It is one of 'start', 'action', 'event', and 'end'.",
                      "example": "start"
                    },
                    "id": {
                      "type": "string",
                      "description": "Activity ID",
                      "example": "9813529a-b01a-4eee-a79c-5016f7b0c772"
                    },
                    "name": {
                      "type": "string",
                      "description": "Activity label",
                      "example": "NewPhoneContact"
                    },
                    "properties": {
                      "type": "object",
                      "properties": {},
                      "description": "Additional properties are stored here",
                      "example": {
                        "displayName": "NewPhoneContact"
                      }
                    }
                  },
                  "$$ref": "#/components/schemas/ActivityRes"
                },
                "description": "Stores list of activities/events",
                "example": {
                  "493751c9-7b87-4e93-9999-084f89f9e17b": {
                    "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                    "name": "NewPhoneContact",
                    "group": "start",
                    "properties": {
                      "name": "NewPhoneContact",
                      "event": "NewPhoneContact",
                      "activityId": "start"
                    }
                  }
                }
              },
              "links": {
                "type": "array",
                "description": "Stores list of links",
                "items": {
                  "title": "LinkRes",
                  "type": "object",
                  "properties": {
                    "conditionExpr": {
                      "type": "string",
                      "description": "Condition expression. It is one of 'out', and 'default'",
                      "example": "out"
                    },
                    "id": {
                      "type": "string",
                      "description": "Link ID",
                      "example": "dea7d650-9734-4fa3-bfc9-2c669415c9e3"
                    },
                    "properties": {
                      "type": "object",
                      "properties": {},
                      "description": "Additional properties are stored here",
                      "example": {
                        "value": "out"
                      }
                    },
                    "sourceActivityId": {
                      "type": "string",
                      "description": "Activity from which the link originates",
                      "example": "1330315f-7012-479a-8126-c767258004e6"
                    },
                    "targetActivityId": {
                      "type": "string",
                      "description": "Activity to which the link connects",
                      "example": "22a8930c-0770-4ab9-8e29-3a5ff1000e81"
                    }
                  },
                  "$$ref": "#/components/schemas/LinkRes"
                }
              }
            },
            "$$ref": "#/components/schemas/ProcRes"
          },
          "runtimeVariables": {
            "type": "array",
            "description": "Output variables of the activities configured in the flow",
            "example": [
              {
                "name": "NewPhoneContact.ANI",
                "type": "string",
                "path": "",
                "source": "Event",
                "activityName": "ANI",
                "displayName": "",
                "uiVisible": true,
                "description": ""
              }
            ],
            "items": {
              "title": "UiRuntimeVariableRes",
              "type": "object",
              "properties": {
                "activityName": {
                  "type": "string",
                  "description": "Name of the activity",
                  "example": "http-request-v2"
                },
                "description": {
                  "type": "string",
                  "description": "Determines whether the variable needs to be visible on the UI",
                  "example": "HTTPRequest_7sz"
                },
                "displayName": {
                  "type": "string",
                  "description": "Display name of the activity",
                  "example": "HTTPRequest_7sz"
                },
                "isSecure": {
                  "type": "boolean",
                  "description": "Determines whether a variable is marked sensitive",
                  "example": false
                },
                "name": {
                  "type": "string",
                  "description": "Name of the runtime variable",
                  "example": "NewPhoneContact.ANI"
                },
                "path": {
                  "type": "string",
                  "description": "Path of the runtime variable",
                  "example": "HTTPRequest_7sz.httpResponseBody"
                },
                "source": {
                  "type": "string",
                  "description": "Source of the runtime variable. Either 'Event' or 'Activity'",
                  "example": "Activity"
                },
                "type": {
                  "type": "string",
                  "description": "Data type of the runtime variable",
                  "example": "string"
                },
                "uiVisible": {
                  "type": "boolean",
                  "description": "Determines whether the variable needs to be visible on the UI",
                  "example": false
                }
              },
              "$$ref": "#/components/schemas/UiRuntimeVariableRes"
            }
          },
          "settings": {
            "type": "array",
            "description": "Settings for the flow version",
            "example": [
              {
                "name": "showActivityWait",
                "value": "true"
              },
              {
                "`type`": "BOOLEAN",
                "group": "activityWait"
              },
              {
                "name": "delayTime",
                "value": "2000"
              },
              {
                "`type`": "INTEGER",
                "group": "activityWait"
              }
            ],
            "items": {
              "title": "FlowVersionSettingRes",
              "type": "object",
              "properties": {
                "group": {
                  "type": "string",
                  "description": "The group the setting belongs to.",
                  "example": "activityWait"
                },
                "name": {
                  "type": "string",
                  "description": "The name of the flow version setting",
                  "example": "delayTime"
                },
                "type": {
                  "type": "string",
                  "description": "The setting type.",
                  "example": "INTEGER"
                },
                "value": {
                  "type": "string",
                  "description": "The setting value.",
                  "example": "2000"
                }
              },
              "$$ref": "#/components/schemas/FlowVersionSettingRes"
            }
          },
          "validating": {
            "type": "boolean",
            "description": "Determines whether the version object needs to be validated",
            "example": false
          },
          "validationResults": {
            "type": "array",
            "description": "Validation errors are stored here",
            "items": {
              "title": "ValidationResultRes",
              "type": "object",
              "properties": {
                "activityId": {
                  "type": "string",
                  "description": "Activity identifier",
                  "example": "e0d7128e-0f80-46c8-9554-9a9ae4dd9e7b"
                },
                "activityLabel": {
                  "type": "string",
                  "description": "Activity label",
                  "example": "PlayMessage_ysg"
                },
                "code": {
                  "type": "string",
                  "description": "Error code",
                  "example": "FC1015"
                },
                "docLink": {
                  "type": "string",
                  "description": "Document link",
                  "example": "https://help.webex.com/en-us/article/n5595zd/Webex-Contact-Center-Setup-and-Administration-Guide"
                },
                "message": {
                  "type": "string",
                  "description": "Error message to be displayed on the UI",
                  "example": "Add descriptions for activities"
                },
                "severity": {
                  "type": "string",
                  "description": "Severity of the error. Either ERROR or RECOMMENDATION",
                  "example": "ERROR"
                }
              },
              "$$ref": "#/components/schemas/ValidationResultRes"
            }
          },
          "variableOrders": {
            "type": "object",
            "description": "Determines the order in which variables appear in the Agent's desktop",
            "additionalProperties": {
              "type": "array",
              "items": {
                "title": "VariableOrderRes",
                "type": "object",
                "properties": {
                  "name": {
                    "type": "string",
                    "description": "Name of the variable in the flow version object",
                    "example": "var1"
                  },
                  "variableSeq": {
                    "type": "string",
                    "description": "Sequence number of the variable",
                    "example": "1"
                  }
                },
                "$$ref": "#/components/schemas/VariableOrderRes"
              }
            },
            "example": {
              "pop-over": [
                {
                  "name": "ani",
                  "variableSeq": "0"
                }
              ]
            }
          },
          "variables": {
            "type": "array",
            "description": "Variables in the version object",
            "items": {
              "title": "FlowVariablesRes",
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Description for the variable",
                  "example": "var1 is meant for loop counter"
                },
                "desktopLabel": {
                  "type": "string",
                  "description": "Variable name shown on Agent Desktop",
                  "example": "var1"
                },
                "id": {
                  "type": "string",
                  "description": "Identifier for the variable",
                  "example": "04b302a9-6d92-4365-8902-9b04bc3bf5f9"
                },
                "isAgentEditable": {
                  "type": "boolean",
                  "description": "Determines whether is eligible for desktop agent to edit",
                  "example": false
                },
                "isCAD": {
                  "type": "boolean",
                  "description": "Determines whether variable is agent viewable",
                  "example": false
                },
                "isReportable": {
                  "type": "boolean",
                  "description": "Determines whether a variable is reportable",
                  "example": false
                },
                "isSecure": {
                  "type": "boolean",
                  "description": "Determines whether a variable is marked sensitive",
                  "example": false
                },
                "name": {
                  "type": "string",
                  "description": "Name of the variable",
                  "example": "var1"
                },
                "overwrite": {
                  "type": "boolean",
                  "description": "Determines whether a global variable has been overwritten",
                  "example": false
                },
                "source": {
                  "type": "string",
                  "description": "Source of the variable (GLOBAL, SUBFLOW_INPUT, SUBFLOW_OUTPUT, an empty string ). It's left empty for subflow local or flow variables",
                  "example": "GLOBAL"
                },
                "type": {
                  "type": "string",
                  "description": "Data type of the variable (STRING, INTEGER, DATETIME, DECIMAL, JSON, BOOLEAN)",
                  "example": "STRING"
                },
                "value": {
                  "type": "string",
                  "description": "Value of the variable",
                  "example": "hello world!"
                }
              },
              "$$ref": "#/components/schemas/FlowVariablesRes"
            }
          },
          "version": {
            "type": "integer",
            "description": "Version Number",
            "format": "int32",
            "example": 1
          }
        },
        "$$ref": "#/components/schemas/FlowVersionRes"
      },
      "lockedAt": {
        "type": "string",
        "description": "Moment at which a user began editing the flow and locked the flow for everyone else.",
        "format": "date-time",
        "example": "2024-02-07T14:10:50.663Z"
      },
      "lockedBy": {
        "type": "string",
        "description": "Email of the account which is currently editing the flow.",
        "example": "user@company.com"
      },
      "orgId": {
        "type": "string",
        "description": "Organization ID.",
        "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
      },
      "preferences": {
        "type": "array",
        "description": "Flow preferences",
        "items": {
          "title": "FlowPreferenceRes",
          "type": "object",
          "properties": {
            "name": {
              "type": "string",
              "description": "The flow preference name.",
              "example": "hideSecureCADWarning"
            },
            "type": {
              "type": "string",
              "description": "The preference type.",
              "example": "Boolean"
            },
            "value": {
              "type": "string",
              "description": "The preference value.",
              "example": "true"
            }
          },
          "$$ref": "#/components/schemas/FlowPreferenceRes"
        }
      },
      "projectId": {
        "type": "string",
        "description": "Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b",
        "example": "5e5c9ad6d61f870d6d778c1b"
      },
      "status": {
        "type": "string",
        "description": "Indicates if this flow has ever been published - is one of 'Draft' or 'Published'.",
        "example": "Draft"
      },
      "tagHistories": {
        "type": "object",
        "description": "Histories of the tags. Tracks how the tags have been assigned to versions chronologically",
        "additionalProperties": {
          "type": "array",
          "items": {
            "title": "FlowProgressionRes",
            "type": "object",
            "properties": {
              "forkFrom": {
                "type": "string",
                "description": "Previous Flow Version holding the tag",
                "example": "65c28d9db2a2375974066579"
              },
              "fvId": {
                "type": "string",
                "description": "Flow Version object ID",
                "example": "65c28d9db2a2375974066579"
              },
              "fvName": {
                "type": "string",
                "description": "Name of the Flow Version object",
                "example": "TestFlow"
              }
            },
            "$$ref": "#/components/schemas/FlowProgressionRes"
          }
        },
        "example": {
          "Latest": [
            {
              "fvId": "63e3fcb0b57f601a2ad62db4",
              "fvName": "HttpTraceTest",
              "forkFrom": "63e3fcb0b57f601a2ad62db4"
            }
          ]
        }
      },
      "tags": {
        "type": "array",
        "description": "Flow tags",
        "items": {
          "title": "FlowTagRes",
          "type": "object",
          "description": "Represents a tag",
          "properties": {
            "default": {
              "type": "boolean",
              "description": "Determines whether the tag is a default tag",
              "example": false
            },
            "displayName": {
              "type": "string",
              "description": "Display name of the tag. It is one of 'Live', 'Test', 'Dev', 'Latest'",
              "example": "Live"
            },
            "flowVersionId": {
              "type": "string",
              "description": "Flow Version object ID to with which the tag is currently associated.",
              "example": "65c28d9db2a2375974066579"
            },
            "id": {
              "type": "string",
              "description": "Identifier of the tag. It is one of 'Live', 'Test', 'Dev', 'Latest",
              "example": "Live"
            },
            "versionNumber": {
              "type": "integer",
              "description": "Associated Flow Version object's version number",
              "format": "int32",
              "example": 1
            }
          },
          "$$ref": "#/components/schemas/FlowTagRes"
        }
      },
      "validating": {
        "type": "boolean",
        "description": "Determines whether the version object needs to be validated.",
        "example": false
      },
      "version": {
        "type": "integer",
        "description": "Version Number.",
        "format": "int32",
        "example": 1
      }
    },
    "$$ref": "#/components/schemas/FlowRes"
  }
  ```
- **`201`** — Created
- **`400`** — Bad request
- **`401`** — Unauthorized
- **`403`** — Forbidden
- **`404`** — Not Found
- **`500`** — Internal Server Error

---

### 5.9 Flows: Save a Flow or Subflow Draft

**Endpoint:** `POST /{orgId}/project/{projectId}/v2/flows/{flowId}`

Save a complete flow/subflow document as the current draft, replacing the existing draft. Submitted `associatedChannels` values are not persisted on save; the draft preserves the existing stored channel metadata. Omitting `associatedChannels` does not default an existing flow to telephony. Pass `expectedVersion` as a query parameter to enable optimistic locking; the request fails with `409 Conflict` if the server-side version does not match. Omit `expectedVersion` to skip the check.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `flowId` | `path` | `string` | Yes | Flow ID. |
| `expectedVersion` | `query` | `integer` | No | Expected current draft version for optimistic locking. The request fails with 409 Conflict if the server-side version does not match. Omit to skip the check. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Request Body Schema

Complete Flow JSON document.

```json
{
  "title": "Flow",
  "type": "object",
  "description": "Flow JSON document. Describes a flow as top-level metadata plus channel metadata and arrays of nodes, edges, variables, event flows, and preferences.",
  "additionalProperties": true,
  "properties": {
    "name": {
      "type": "string",
      "description": "Name of the flow.",
      "example": "SamplePlayMessageFlow"
    },
    "flowType": {
      "type": "string",
      "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
      "enum": [
        "FLOW",
        "SUBFLOW"
      ],
      "example": "FLOW"
    },
    "associatedChannels": {
      "type": "array",
      "description": "Channels associated with the flow. Export and import payloads preserve this metadata so channel-specific activities, such as `customMessaging` activities, can be validated and resolved correctly. All entries must use the same effective `channelType` for a given flow; mixed channel types are rejected by the backend. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
      "items": {
        "title": "FlowAssociatedChannel",
        "type": "object",
        "description": "Represents a channel associated with a Flow document.",
        "required": [
          "channelType"
        ],
        "properties": {
          "channelType": {
            "type": "string",
            "minLength": 1,
            "description": "Required non-empty channel type associated with the flow document.",
            "example": "customMessaging"
          },
          "id": {
            "type": "string",
            "description": "Identifier of the associated channel. For non-telephony channels, provide the channel identifier expected by the referenced activities.",
            "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
          },
          "name": {
            "type": "string",
            "description": "Display name of the associated channel. For non-telephony channels, provide the matching channel name used by the referenced activities.",
            "example": "Task Queue 1"
          }
        },
        "$$ref": "#/components/schemas/FlowV2AssociatedChannel"
      },
      "example": [
        {
          "channelType": "customMessaging",
          "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
          "name": "Task Queue 1"
        }
      ]
    },
    "description": {
      "type": "string",
      "description": "Human-readable description of the flow.",
      "example": "Minimal sample flow: greet the caller, then disconnect"
    },
    "version": {
      "type": "integer",
      "format": "int64",
      "description": "Monotonically increasing version number of the document.",
      "example": 3
    },
    "status": {
      "type": "string",
      "description": "Lifecycle state of the document. One of `Draft` or `Published`.",
      "enum": [
        "Draft",
        "Published"
      ],
      "example": "Draft"
    },
    "nodes": {
      "type": "array",
      "description": "Activity nodes in the main flow process. The flow must include exactly one start node (`activityType: start`).",
      "items": {
        "title": "FlowNode",
        "type": "object",
        "description": "A node in a flow process graph. Each node represents one activity instance.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Stable, unique node identifier within the flow.",
            "example": "node-welcome"
          },
          "name": {
            "type": "string",
            "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
            "example": "WelcomeMessage"
          },
          "activityType": {
            "type": "string",
            "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
            "example": "action"
          },
          "properties": {
            "type": "object",
            "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
            "additionalProperties": true,
            "example": {
              "activityName": "play-message",
              "prompt": {
                "promptType": "text",
                "text": "Thank you for calling. Goodbye.",
                "textType": "text"
              }
            }
          }
        },
        "$$ref": "#/components/schemas/FlowV2Node"
      }
    },
    "edges": {
      "type": "array",
      "description": "Edges connecting nodes in the main flow process.",
      "items": {
        "title": "FlowEdge",
        "type": "object",
        "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
            "example": "edge-1"
          },
          "from": {
            "type": "string",
            "description": "Name of the source node. Must reference a node in the same process.",
            "example": "NewContact"
          },
          "to": {
            "type": "string",
            "description": "Name of the target node. Must reference a node in the same process.",
            "example": "WelcomeMessage"
          },
          "condition": {
            "type": "string",
            "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
            "example": "out"
          },
          "properties": {
            "type": "object",
            "description": "Optional edge properties (for example, the condition value for a branching port).",
            "additionalProperties": true,
            "example": {}
          }
        },
        "$$ref": "#/components/schemas/FlowV2Edge"
      }
    },
    "variables": {
      "type": "array",
      "description": "Flow variables.",
      "items": {
        "title": "FlowVariable",
        "type": "object",
        "description": "A flow variable.",
        "additionalProperties": true,
        "properties": {
          "name": {
            "type": "string",
            "description": "Variable name.",
            "example": "FlowVar1"
          },
          "type": {
            "type": "string",
            "description": "Variable data type (for example, `STRING`, `INTEGER`, `BOOLEAN`).",
            "example": "STRING"
          },
          "value": {
            "type": "string",
            "description": "Default value as a string.",
            "example": "var1"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the variable.",
            "example": ""
          },
          "isCAD": {
            "type": "boolean",
            "description": "True if this variable is exposed as Call-Associated Data.",
            "example": true
          },
          "isAgentEditable": {
            "type": "boolean",
            "description": "True if agents can edit the variable value at runtime.",
            "example": true
          },
          "isReportable": {
            "type": "boolean",
            "description": "True if the variable is included in reporting.",
            "example": false
          },
          "isSecure": {
            "type": "boolean",
            "description": "True if the variable holds sensitive data and must be masked in logs and reports.",
            "example": false
          }
        },
        "$$ref": "#/components/schemas/FlowV2Variable"
      }
    },
    "eventFlows": {
      "title": "FlowEventFlow",
      "type": "object",
      "description": "Event-handler process (nodes and edges) that runs when a bound event fires.",
      "additionalProperties": true,
      "properties": {
        "nodes": {
          "type": "array",
          "description": "Activity nodes in the event-handler process.",
          "items": {
            "title": "FlowNode",
            "type": "object",
            "description": "A node in a flow process graph. Each node represents one activity instance.",
            "additionalProperties": true,
            "properties": {
              "id": {
                "type": "string",
                "description": "Stable, unique node identifier within the flow.",
                "example": "node-welcome"
              },
              "name": {
                "type": "string",
                "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                "example": "WelcomeMessage"
              },
              "activityType": {
                "type": "string",
                "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
                "example": "action"
              },
              "properties": {
                "type": "object",
                "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
                "additionalProperties": true,
                "example": {
                  "activityName": "play-message",
                  "prompt": {
                    "promptType": "text",
                    "text": "Thank you for calling. Goodbye.",
                    "textType": "text"
                  }
                }
              }
            },
            "$$ref": "#/components/schemas/FlowV2Node"
          }
        },
        "edges": {
          "type": "array",
          "description": "Edges in the event-handler process.",
          "items": {
            "title": "FlowEdge",
            "type": "object",
            "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
            "additionalProperties": true,
            "properties": {
              "id": {
                "type": "string",
                "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                "example": "edge-1"
              },
              "from": {
                "type": "string",
                "description": "Name of the source node. Must reference a node in the same process.",
                "example": "NewContact"
              },
              "to": {
                "type": "string",
                "description": "Name of the target node. Must reference a node in the same process.",
                "example": "WelcomeMessage"
              },
              "condition": {
                "type": "string",
                "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
                "example": "out"
              },
              "properties": {
                "type": "object",
                "description": "Optional edge properties (for example, the condition value for a branching port).",
                "additionalProperties": true,
                "example": {}
              }
            },
            "$$ref": "#/components/schemas/FlowV2Edge"
          }
        }
      }
    },
    "preferences": {
      "type": "array",
      "description": "Flow-level preferences.",
      "items": {
        "title": "FlowPreference",
        "type": "object",
        "description": "A flow-level preference.",
        "additionalProperties": true,
        "properties": {
          "name": {
            "type": "string",
            "description": "Preference name.",
            "example": "hideSecureCADWarning"
          },
          "type": {
            "type": "string",
            "description": "Preference value type.",
            "example": "Boolean"
          },
          "value": {
            "type": "string",
            "description": "Preference value, encoded as a string.",
            "example": "true"
          }
        },
        "$$ref": "#/components/schemas/FlowV2Preference"
      }
    }
  },
  "example": {
    "name": "SamplePlayMessageFlow",
    "flowType": "FLOW",
    "description": "Minimal sample flow: greet the caller, then disconnect",
    "variables": [],
    "nodes": [
      {
        "id": "node-start",
        "name": "NewContact",
        "activityType": "start",
        "properties": {
          "activityName": "start",
          "flowType": {
            "eventSourceName": "WebexContactCenter",
            "eventClassificationName": "VoiceInteractions",
            "eventSpecificationName": "ContactStartWorkflow"
          }
        }
      },
      {
        "id": "node-welcome",
        "name": "WelcomeMessage",
        "activityType": "action",
        "properties": {
          "activityName": "play-message",
          "prompt": {
            "promptType": "text",
            "text": "Thank you for calling. Goodbye.",
            "textType": "text"
          }
        }
      },
      {
        "id": "node-end",
        "name": "DisconnectContact",
        "activityType": "end",
        "properties": {
          "activityName": "disconnect-contact"
        }
      }
    ],
    "edges": [
      {
        "id": "edge-1",
        "from": "NewContact",
        "to": "WelcomeMessage",
        "condition": "out",
        "properties": {}
      },
      {
        "id": "edge-2",
        "from": "WelcomeMessage",
        "to": "DisconnectContact",
        "condition": "default",
        "properties": {}
      }
    ],
    "eventFlows": {
      "nodes": [
        {
          "id": "event-global-error",
          "name": "GlobalErrorHandling",
          "activityType": "event",
          "properties": {
            "activityName": "event",
            "eventSourceName": "WebexContactCenter",
            "eventClassificationName": "VoiceInteractions",
            "eventSpecificationName": "GlobalErrorHandling"
          }
        },
        {
          "id": "event-end",
          "name": "EndOnError",
          "activityType": "end",
          "properties": {
            "activityName": "disconnect-contact"
          }
        }
      ],
      "edges": [
        {
          "id": "event-edge-1",
          "from": "GlobalErrorHandling",
          "to": "EndOnError",
          "condition": "out",
          "properties": {}
        }
      ]
    }
  },
  "$$ref": "#/components/schemas/FlowV2"
}
```

#### Responses

- **`200`** — Updated flow metadata, including the new `version`.
  ```json
  {
    "title": "FlowMetadata",
    "type": "object",
    "description": "Result envelope returned for a flow on import, save draft, and patch draft. The persisted flow document is returned under `flow` (the server-assigned flow ID is `flow.id`), alongside any preflight warnings raised during the operation.",
    "additionalProperties": true,
    "properties": {
      "flow": {
        "title": "FlowSummary",
        "type": "object",
        "description": "The persisted flow document, including the server-assigned `id`.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Server-assigned flow ID.",
            "example": "661c7bc712eaf357de7e4aeb"
          },
          "orgId": {
            "type": "string",
            "description": "Organization ID that owns the flow.",
            "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
          },
          "version": {
            "type": "integer",
            "format": "int64",
            "description": "Current version number of the flow document.",
            "example": 0
          },
          "flowType": {
            "type": "string",
            "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
            "enum": [
              "FLOW",
              "SUBFLOW"
            ],
            "example": "FLOW"
          },
          "name": {
            "type": "string",
            "description": "Flow name.",
            "example": "SamplePlayMessageFlow"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the flow.",
            "example": "Minimal sample flow: greet the caller, then disconnect"
          },
          "status": {
            "type": "string",
            "description": "Lifecycle state. One of `Draft` or `Published`.",
            "enum": [
              "Draft",
              "Published"
            ],
            "example": "Draft"
          },
          "createdBy": {
            "type": "string",
            "description": "User ID that created the flow.",
            "example": "user@example.com"
          },
          "associatedChannels": {
            "type": "array",
            "description": "Channels associated with the flow. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
            "items": {
              "title": "FlowAssociatedChannel",
              "type": "object",
              "description": "Represents a channel associated with a Flow document.",
              "required": [
                "channelType"
              ],
              "properties": {
                "channelType": {
                  "type": "string",
                  "minLength": 1,
                  "description": "Required non-empty channel type associated with the flow document.",
                  "example": "customMessaging"
                },
                "id": {
                  "type": "string",
                  "description": "Identifier of the associated channel. For non-telephony channels, provide the channel identifier expected by the referenced activities.",
                  "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
                },
                "name": {
                  "type": "string",
                  "description": "Display name of the associated channel. For non-telephony channels, provide the matching channel name used by the referenced activities.",
                  "example": "Task Queue 1"
                }
              },
              "$$ref": "#/components/schemas/FlowV2AssociatedChannel"
            },
            "example": [
              {
                "channelType": "customMessaging",
                "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
                "name": "Task Queue 1"
              }
            ]
          },
          "createdDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the flow was first created.",
            "example": "2026-01-15T09:12:00.000Z"
          },
          "lastModifiedBy": {
            "type": "string",
            "description": "User ID that last modified the flow.",
            "example": "user@example.com"
          },
          "lastModifiedDate": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp the flow was last modified.",
            "example": "2026-05-20T14:30:00.000Z"
          }
        },
        "example": {
          "id": "661c7bc712eaf357de7e4aeb",
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "version": 0,
          "flowType": "FLOW",
          "name": "SamplePlayMessageFlow",
          "description": "Minimal sample flow: greet the caller, then disconnect",
          "status": "Draft",
          "createdBy": "user@example.com",
          "createdDate": "2026-01-15T09:12:00.000Z",
          "lastModifiedBy": "user@example.com",
          "lastModifiedDate": "2026-05-20T14:30:00.000Z"
        }
      },
      "preflightWarnings": {
        "type": "array",
        "description": "Non-blocking warnings raised while persisting the flow (for example, references that resolve but are flagged for review). Empty when there are none.",
        "items": {
          "type": "object",
          "additionalProperties": true
        },
        "example": []
      },
      "preflightWarningsCount": {
        "type": "integer",
        "format": "int32",
        "description": "Number of entries in `preflightWarnings`.",
        "example": 0
      }
    },
    "example": {
      "flow": {
        "id": "661c7bc712eaf357de7e4aeb",
        "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
        "version": 0,
        "flowType": "FLOW",
        "name": "SamplePlayMessageFlow",
        "description": "Minimal sample flow: greet the caller, then disconnect",
        "status": "Draft",
        "createdBy": "user@example.com",
        "createdDate": "2026-01-15T09:12:00.000Z",
        "lastModifiedBy": "user@example.com",
        "lastModifiedDate": "2026-05-20T14:30:00.000Z"
      },
      "preflightWarnings": [],
      "preflightWarningsCount": 0
    },
    "$$ref": "#/components/schemas/FlowV2Metadata"
  }
  ```
- **`400`** — Bad Request.
  ```json
  {
    "title": "FlowErrorResponse",
    "type": "object",
    "description": "Standard error envelope returned by flow endpoints. For 400 (bad request) and 422 (validation failure), `details[]` carries field-level error information.",
    "additionalProperties": true,
    "example": {
      "code": "INVALID_FLOW",
      "message": "Flow document failed validation.",
      "details": [
        {
          "path": "/nodes/2/inputs/queue",
          "code": "UNKNOWN_QUEUE",
          "message": "Queue 'Main_Support_Quueue' was not found in the project."
        }
      ]
    },
    "properties": {
      "code": {
        "type": "string",
        "description": "Stable, machine-readable error code.",
        "example": "INVALID_FLOW"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Flow document failed validation."
      },
      "details": {
        "type": "array",
        "description": "Per-issue error details. Populated for 400 and 422 responses.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      }
    },
    "$$ref": "#/components/schemas/FlowV2ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`409`** — Conflict — `expectedVersion` does not match the current draft version.
- **`422`** — Unprocessable Entity — flow document failed validation.
  ```json
  {
    "title": "FlowValidationResult",
    "type": "object",
    "description": "Result of validating a flow document.",
    "example": {
      "valid": false,
      "errors": [
        {
          "activityName": "start",
          "condition": "onTimeoutBOGUS",
          "from": "NewContact",
          "suggestion": "Use one of: out",
          "message": "Condition 'onTimeoutBOGUS' is not valid for activity 'start'.",
          "severity": "ERROR",
          "edge": "NewContact->WelcomeMessage(onTimeoutBOGUS)"
        }
      ],
      "warnings": [
        {
          "severity": "RECOMMENDATION",
          "code": "FC1007",
          "message": "Add descriptions for activities"
        }
      ],
      "summary": "1 error(s), 1 warning(s)."
    },
    "properties": {
      "valid": {
        "type": "boolean",
        "description": "True if the document passed validation."
      },
      "errors": {
        "type": "array",
        "description": "Blocking errors. Empty when `valid` is true.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      },
      "warnings": {
        "type": "array",
        "description": "Non-blocking warnings and recommendations.",
        "items": {
          "title": "FlowValidationWarning",
          "type": "object",
          "description": "A single non-blocking validation warning or recommendation against a flow document.",
          "properties": {
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "WARNING",
                "RECOMMENDATION"
              ],
              "example": "RECOMMENDATION"
            },
            "code": {
              "type": "string",
              "description": "Stable warning code.",
              "example": "FC1007"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the warning.",
              "example": "Add descriptions for activities"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationWarning"
        }
      },
      "summary": {
        "type": "string",
        "description": "Human-readable summary of the validation outcome.",
        "example": "Flow looks valid for import/save."
      }
    },
    "$$ref": "#/components/schemas/FlowV2ValidationResult"
  }
  ```
- **`429`** — Too Many Requests.

---

### 5.10 Flows: Search Flows

**Endpoint:** `GET /{orgId}/project/{projectId}/flows:search`

Returns a list of flows in response. The search is case-sensitive.

Scope: `cjp:config_read`. Roles: [`Organizational Full Admin`, `Supervisor`, `Contact Center Service Admin`, `User Admin`]

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `query` | `query` | `string` | Yes | Searches for flows with the given query. The search is case-sensitive. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW' or 'ALL'. Default value is 'ALL'. |
| `page` | `query` | `integer` | No | Defines the number of the displayed page. The page number starts from 0. |
| `size` | `query` | `integer` | No | Defines the number of items to be displayed on a page. If the number specified is more than allowed max page size, the API will automatically adjust the page size to the max page size. |
| `keyValueFilter` | `query` | `string` | No | Filters results based on key-value pairs. Format: 'key1&#124;value1,key2&#124;value2'. This will add a filter on normalizedFlow collection directly instead of running query on atlas. |

#### Responses

- **`200`** — OK
  ```json
  {
    "title": "FlowSearchResponse",
    "type": "object",
    "description": "Paginated list of flows matching the search criteria.",
    "example": {
      "pageInfo": {
        "currentPage": 0,
        "totalRecords": 8,
        "pageSize": 3,
        "totalPages": 3
      },
      "data": [
        {
          "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
          "id": "6501eae8d7974a1c1d4c25d3",
          "name": "Test_Flow",
          "flowType": "FLOW",
          "lastModifiedDate": "2026-02-10T01:59:02.213Z"
        }
      ]
    },
    "properties": {
      "pageInfo": {
        "title": "FlowSearchPageInfo",
        "type": "object",
        "description": "Pagination metadata for a flow search response.",
        "properties": {
          "currentPage": {
            "type": "integer",
            "description": "Zero-based index of the current page.",
            "format": "int32",
            "example": 0
          },
          "totalRecords": {
            "type": "integer",
            "description": "Total number of flows matching the search criteria across all pages.",
            "format": "int32",
            "example": 8
          },
          "pageSize": {
            "type": "integer",
            "description": "Number of items on the current page.",
            "format": "int32",
            "example": 3
          },
          "totalPages": {
            "type": "integer",
            "description": "Total number of pages available for the search criteria.",
            "format": "int32",
            "example": 3
          }
        },
        "$$ref": "#/components/schemas/FlowSearchPageInfo"
      },
      "data": {
        "type": "array",
        "description": "Flows matching the search criteria for the current page.",
        "items": {
          "title": "FlowSearchResult",
          "type": "object",
          "description": "Summary information for a flow returned by the search API.",
          "properties": {
            "orgId": {
              "type": "string",
              "description": "Organization ID.",
              "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
            },
            "id": {
              "type": "string",
              "description": "Flow ID.",
              "example": "6501eae8d7974a1c1d4c25d3"
            },
            "name": {
              "type": "string",
              "description": "Name of the flow.",
              "example": "Test_Flow"
            },
            "flowType": {
              "type": "string",
              "description": "Either of 'FLOW' or 'SUBFLOW'.",
              "example": "FLOW"
            },
            "lastModifiedDate": {
              "type": "string",
              "description": "Date the flow was last modified.",
              "format": "date-time",
              "example": "2026-02-10T01:59:02.213Z"
            }
          },
          "$$ref": "#/components/schemas/FlowSearchResult"
        }
      }
    },
    "$$ref": "#/components/schemas/FlowSearchResponse"
  }
  ```
- **`400`** — Bad request
- **`401`** — Unauthorized
- **`403`** — Forbidden
- **`404`** — Not Found
- **`500`** — Internal Server Error

---

### 5.11 Flows: Unlock a Flow or Subflow

**Endpoint:** `POST /{orgId}/project/{projectId}/flows/{flowId}:unlock`

Release the lock on a flow to allow other users to edit it.

Scope: `cjp:config_write`. Roles: [`Organizational Full Admin`, `Contact Center Service Admin`]

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `flowId` | `path` | `string` | Yes | Flow ID. |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Responses

- **`200`** — Unlock confirmation.
  ```json
  {
    "title": "FlowLockResponse",
    "type": "string",
    "description": "Lock/unlock acknowledgement. Returns the literal JSON string \"OK\" on success. Locks auto-expire after 15 minutes of inactivity.",
    "example": "OK",
    "$$ref": "#/components/schemas/FlowLockResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

### 5.12 Flows: Validate a Flow or Subflow

**Endpoint:** `POST /{orgId}/project/{projectId}/v2/flows:validate`

Dry-run validate a flow/subflow definition without persisting it. Use this to check correctness before importing. Include `associatedChannels` to preserve the channel metadata that import and export payloads round-trip. Validation requests where `associatedChannels` is missing or empty are treated as telephony flows, and dry-run validation does not derive the effective channel from `associatedChannels`.

Note: validation is more lenient than import. A flow that passes `:validate` can still be rejected by `:import` (for example, a missing start activity), so a successful validation does not guarantee a successful import.

Scope: `cjp:config_write`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |

#### Request Body Schema

Flow JSON document to validate.

```json
{
  "title": "Flow",
  "type": "object",
  "description": "Flow JSON document. Describes a flow as top-level metadata plus channel metadata and arrays of nodes, edges, variables, event flows, and preferences.",
  "additionalProperties": true,
  "properties": {
    "name": {
      "type": "string",
      "description": "Name of the flow.",
      "example": "SamplePlayMessageFlow"
    },
    "flowType": {
      "type": "string",
      "description": "Flow type. One of `FLOW` or `SUBFLOW`.",
      "enum": [
        "FLOW",
        "SUBFLOW"
      ],
      "example": "FLOW"
    },
    "associatedChannels": {
      "type": "array",
      "description": "Channels associated with the flow. Export and import payloads preserve this metadata so channel-specific activities, such as `customMessaging` activities, can be validated and resolved correctly. All entries must use the same effective `channelType` for a given flow; mixed channel types are rejected by the backend. If associatedChannels key is missing or empty, it will be treated as telephony flow.",
      "items": {
        "title": "FlowAssociatedChannel",
        "type": "object",
        "description": "Represents a channel associated with a Flow document.",
        "required": [
          "channelType"
        ],
        "properties": {
          "channelType": {
            "type": "string",
            "minLength": 1,
            "description": "Required non-empty channel type associated with the flow document.",
            "example": "customMessaging"
          },
          "id": {
            "type": "string",
            "description": "Identifier of the associated channel. For non-telephony channels, provide the channel identifier expected by the referenced activities.",
            "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
          },
          "name": {
            "type": "string",
            "description": "Display name of the associated channel. For non-telephony channels, provide the matching channel name used by the referenced activities.",
            "example": "Task Queue 1"
          }
        },
        "$$ref": "#/components/schemas/FlowV2AssociatedChannel"
      },
      "example": [
        {
          "channelType": "customMessaging",
          "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
          "name": "Task Queue 1"
        }
      ]
    },
    "description": {
      "type": "string",
      "description": "Human-readable description of the flow.",
      "example": "Minimal sample flow: greet the caller, then disconnect"
    },
    "version": {
      "type": "integer",
      "format": "int64",
      "description": "Monotonically increasing version number of the document.",
      "example": 3
    },
    "status": {
      "type": "string",
      "description": "Lifecycle state of the document. One of `Draft` or `Published`.",
      "enum": [
        "Draft",
        "Published"
      ],
      "example": "Draft"
    },
    "nodes": {
      "type": "array",
      "description": "Activity nodes in the main flow process. The flow must include exactly one start node (`activityType: start`).",
      "items": {
        "title": "FlowNode",
        "type": "object",
        "description": "A node in a flow process graph. Each node represents one activity instance.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Stable, unique node identifier within the flow.",
            "example": "node-welcome"
          },
          "name": {
            "type": "string",
            "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
            "example": "WelcomeMessage"
          },
          "activityType": {
            "type": "string",
            "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
            "example": "action"
          },
          "properties": {
            "type": "object",
            "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
            "additionalProperties": true,
            "example": {
              "activityName": "play-message",
              "prompt": {
                "promptType": "text",
                "text": "Thank you for calling. Goodbye.",
                "textType": "text"
              }
            }
          }
        },
        "$$ref": "#/components/schemas/FlowV2Node"
      }
    },
    "edges": {
      "type": "array",
      "description": "Edges connecting nodes in the main flow process.",
      "items": {
        "title": "FlowEdge",
        "type": "object",
        "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
        "additionalProperties": true,
        "properties": {
          "id": {
            "type": "string",
            "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
            "example": "edge-1"
          },
          "from": {
            "type": "string",
            "description": "Name of the source node. Must reference a node in the same process.",
            "example": "NewContact"
          },
          "to": {
            "type": "string",
            "description": "Name of the target node. Must reference a node in the same process.",
            "example": "WelcomeMessage"
          },
          "condition": {
            "type": "string",
            "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
            "example": "out"
          },
          "properties": {
            "type": "object",
            "description": "Optional edge properties (for example, the condition value for a branching port).",
            "additionalProperties": true,
            "example": {}
          }
        },
        "$$ref": "#/components/schemas/FlowV2Edge"
      }
    },
    "variables": {
      "type": "array",
      "description": "Flow variables.",
      "items": {
        "title": "FlowVariable",
        "type": "object",
        "description": "A flow variable.",
        "additionalProperties": true,
        "properties": {
          "name": {
            "type": "string",
            "description": "Variable name.",
            "example": "FlowVar1"
          },
          "type": {
            "type": "string",
            "description": "Variable data type (for example, `STRING`, `INTEGER`, `BOOLEAN`).",
            "example": "STRING"
          },
          "value": {
            "type": "string",
            "description": "Default value as a string.",
            "example": "var1"
          },
          "description": {
            "type": "string",
            "description": "Human-readable description of the variable.",
            "example": ""
          },
          "isCAD": {
            "type": "boolean",
            "description": "True if this variable is exposed as Call-Associated Data.",
            "example": true
          },
          "isAgentEditable": {
            "type": "boolean",
            "description": "True if agents can edit the variable value at runtime.",
            "example": true
          },
          "isReportable": {
            "type": "boolean",
            "description": "True if the variable is included in reporting.",
            "example": false
          },
          "isSecure": {
            "type": "boolean",
            "description": "True if the variable holds sensitive data and must be masked in logs and reports.",
            "example": false
          }
        },
        "$$ref": "#/components/schemas/FlowV2Variable"
      }
    },
    "eventFlows": {
      "title": "FlowEventFlow",
      "type": "object",
      "description": "Event-handler process (nodes and edges) that runs when a bound event fires.",
      "additionalProperties": true,
      "properties": {
        "nodes": {
          "type": "array",
          "description": "Activity nodes in the event-handler process.",
          "items": {
            "title": "FlowNode",
            "type": "object",
            "description": "A node in a flow process graph. Each node represents one activity instance.",
            "additionalProperties": true,
            "properties": {
              "id": {
                "type": "string",
                "description": "Stable, unique node identifier within the flow.",
                "example": "node-welcome"
              },
              "name": {
                "type": "string",
                "description": "Node name. Referenced by edges (`from`/`to`) and used as the patch-merge key for `upsert_nodes` and `remove_node_names`.",
                "example": "WelcomeMessage"
              },
              "activityType": {
                "type": "string",
                "description": "Category of node. One of `start`, `action`, `event`, or `end`. A flow must contain exactly one `start` node.",
                "example": "action"
              },
              "properties": {
                "type": "object",
                "description": "Activity configuration. Always includes `activityName` (the activity type this node instantiates, matching an `activityName` from `listActivityDefinitions`); the remaining keys are the activity's input values and depend on the activity definition. For channel-specific activities, channel identifiers such as `channelName` should correspond to entries in `associatedChannels`.",
                "additionalProperties": true,
                "example": {
                  "activityName": "play-message",
                  "prompt": {
                    "promptType": "text",
                    "text": "Thank you for calling. Goodbye.",
                    "textType": "text"
                  }
                }
              }
            },
            "$$ref": "#/components/schemas/FlowV2Node"
          }
        },
        "edges": {
          "type": "array",
          "description": "Edges in the event-handler process.",
          "items": {
            "title": "FlowEdge",
            "type": "object",
            "description": "An edge connecting two flow nodes. Edge `condition` aliases are normalized server-side: `done` is rewritten to `out`, and `defaultBranch` is rewritten to `default`.",
            "additionalProperties": true,
            "properties": {
              "id": {
                "type": "string",
                "description": "Stable, unique edge identifier within the flow. Used as the patch-merge key for `upsert_edges` and `remove_edge_keys`.",
                "example": "edge-1"
              },
              "from": {
                "type": "string",
                "description": "Name of the source node. Must reference a node in the same process.",
                "example": "NewContact"
              },
              "to": {
                "type": "string",
                "description": "Name of the target node. Must reference a node in the same process.",
                "example": "WelcomeMessage"
              },
              "condition": {
                "type": "string",
                "description": "Branch condition this edge fires on. Aliases: `done` -> `out`, `defaultBranch` -> `default`.",
                "example": "out"
              },
              "properties": {
                "type": "object",
                "description": "Optional edge properties (for example, the condition value for a branching port).",
                "additionalProperties": true,
                "example": {}
              }
            },
            "$$ref": "#/components/schemas/FlowV2Edge"
          }
        }
      }
    },
    "preferences": {
      "type": "array",
      "description": "Flow-level preferences.",
      "items": {
        "title": "FlowPreference",
        "type": "object",
        "description": "A flow-level preference.",
        "additionalProperties": true,
        "properties": {
          "name": {
            "type": "string",
            "description": "Preference name.",
            "example": "hideSecureCADWarning"
          },
          "type": {
            "type": "string",
            "description": "Preference value type.",
            "example": "Boolean"
          },
          "value": {
            "type": "string",
            "description": "Preference value, encoded as a string.",
            "example": "true"
          }
        },
        "$$ref": "#/components/schemas/FlowV2Preference"
      }
    }
  },
  "example": {
    "name": "SamplePlayMessageFlow",
    "flowType": "FLOW",
    "description": "Minimal sample flow: greet the caller, then disconnect",
    "variables": [],
    "nodes": [
      {
        "id": "node-start",
        "name": "NewContact",
        "activityType": "start",
        "properties": {
          "activityName": "start",
          "flowType": {
            "eventSourceName": "WebexContactCenter",
            "eventClassificationName": "VoiceInteractions",
            "eventSpecificationName": "ContactStartWorkflow"
          }
        }
      },
      {
        "id": "node-welcome",
        "name": "WelcomeMessage",
        "activityType": "action",
        "properties": {
          "activityName": "play-message",
          "prompt": {
            "promptType": "text",
            "text": "Thank you for calling. Goodbye.",
            "textType": "text"
          }
        }
      },
      {
        "id": "node-end",
        "name": "DisconnectContact",
        "activityType": "end",
        "properties": {
          "activityName": "disconnect-contact"
        }
      }
    ],
    "edges": [
      {
        "id": "edge-1",
        "from": "NewContact",
        "to": "WelcomeMessage",
        "condition": "out",
        "properties": {}
      },
      {
        "id": "edge-2",
        "from": "WelcomeMessage",
        "to": "DisconnectContact",
        "condition": "default",
        "properties": {}
      }
    ],
    "eventFlows": {
      "nodes": [
        {
          "id": "event-global-error",
          "name": "GlobalErrorHandling",
          "activityType": "event",
          "properties": {
            "activityName": "event",
            "eventSourceName": "WebexContactCenter",
            "eventClassificationName": "VoiceInteractions",
            "eventSpecificationName": "GlobalErrorHandling"
          }
        },
        {
          "id": "event-end",
          "name": "EndOnError",
          "activityType": "end",
          "properties": {
            "activityName": "disconnect-contact"
          }
        }
      ],
      "edges": [
        {
          "id": "event-edge-1",
          "from": "GlobalErrorHandling",
          "to": "EndOnError",
          "condition": "out",
          "properties": {}
        }
      ]
    }
  },
  "$$ref": "#/components/schemas/FlowV2"
}
```

#### Responses

- **`200`** — Validation result.
  ```json
  {
    "title": "FlowValidationResult",
    "type": "object",
    "description": "Result of validating a flow document.",
    "example": {
      "valid": false,
      "errors": [
        {
          "activityName": "start",
          "condition": "onTimeoutBOGUS",
          "from": "NewContact",
          "suggestion": "Use one of: out",
          "message": "Condition 'onTimeoutBOGUS' is not valid for activity 'start'.",
          "severity": "ERROR",
          "edge": "NewContact->WelcomeMessage(onTimeoutBOGUS)"
        }
      ],
      "warnings": [
        {
          "severity": "RECOMMENDATION",
          "code": "FC1007",
          "message": "Add descriptions for activities"
        }
      ],
      "summary": "1 error(s), 1 warning(s)."
    },
    "properties": {
      "valid": {
        "type": "boolean",
        "description": "True if the document passed validation."
      },
      "errors": {
        "type": "array",
        "description": "Blocking errors. Empty when `valid` is true.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      },
      "warnings": {
        "type": "array",
        "description": "Non-blocking warnings and recommendations.",
        "items": {
          "title": "FlowValidationWarning",
          "type": "object",
          "description": "A single non-blocking validation warning or recommendation against a flow document.",
          "properties": {
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "WARNING",
                "RECOMMENDATION"
              ],
              "example": "RECOMMENDATION"
            },
            "code": {
              "type": "string",
              "description": "Stable warning code.",
              "example": "FC1007"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the warning.",
              "example": "Add descriptions for activities"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationWarning"
        }
      },
      "summary": {
        "type": "string",
        "description": "Human-readable summary of the validation outcome.",
        "example": "Flow looks valid for import/save."
      }
    },
    "$$ref": "#/components/schemas/FlowV2ValidationResult"
  }
  ```
- **`400`** — Bad Request — Invalid flow schema or missing required fields.
  ```json
  {
    "title": "FlowErrorResponse",
    "type": "object",
    "description": "Standard error envelope returned by flow endpoints. For 400 (bad request) and 422 (validation failure), `details[]` carries field-level error information.",
    "additionalProperties": true,
    "example": {
      "code": "INVALID_FLOW",
      "message": "Flow document failed validation.",
      "details": [
        {
          "path": "/nodes/2/inputs/queue",
          "code": "UNKNOWN_QUEUE",
          "message": "Queue 'Main_Support_Quueue' was not found in the project."
        }
      ]
    },
    "properties": {
      "code": {
        "type": "string",
        "description": "Stable, machine-readable error code.",
        "example": "INVALID_FLOW"
      },
      "message": {
        "type": "string",
        "description": "Human-readable error message.",
        "example": "Flow document failed validation."
      },
      "details": {
        "type": "array",
        "description": "Per-issue error details. Populated for 400 and 422 responses.",
        "items": {
          "title": "FlowValidationError",
          "type": "object",
          "description": "A single validation error against a flow document.",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity the error relates to.",
              "example": "play-message"
            },
            "condition": {
              "type": "string",
              "description": "Edge condition the error relates to, when applicable.",
              "example": "onTimeout"
            },
            "from": {
              "type": "string",
              "description": "Source node label of the offending edge, when applicable.",
              "example": "WelcomeMessage"
            },
            "edge": {
              "type": "string",
              "description": "Human-readable description of the offending edge, when applicable.",
              "example": "WelcomeMessage->DisconnectContact(onTimeout)"
            },
            "suggestion": {
              "type": "string",
              "description": "Suggested fix.",
              "example": "Use one of: default, error"
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the error.",
              "example": "Condition 'onTimeout' is not valid for activity 'play-message'."
            },
            "severity": {
              "type": "string",
              "description": "Severity of the issue.",
              "enum": [
                "ERROR"
              ],
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/FlowV2ValidationError"
        }
      }
    },
    "$$ref": "#/components/schemas/FlowV2ErrorResponse"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

### 5.13 Flows: Validate an Existing Flow or Subflow Draft

**Endpoint:** `GET /{orgId}/project/{projectId}/v2/flows/{flowId}:validate`

Validate the current draft of an existing flow/subflow (read-only operation). Validation reads the draft as stored. Drafts where `associatedChannels` is missing or empty are treated as telephony flows, and validation does not derive the effective channel from `associatedChannels`.

Scope: `cjp:config_read`

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `flowId` | `path` | `string` | Yes | Flow ID. |
| `versionId` | `query` | `string` | No | Version to validate. Use 'draft' for the current draft, or a specific version ObjectId. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Responses

- **`200`** — Validation result.
  ```json
  {
    "title": "FlowDraftValidationResult",
    "type": "object",
    "description": "Result of validating a stored flow draft. Issues are returned under `results`.",
    "example": {
      "valid": true,
      "results": [
        {
          "code": "FC1007",
          "docLink": "",
          "message": "Add descriptions for activities",
          "severity": "RECOMMENDATION",
          "activityLabel": ""
        }
      ]
    },
    "properties": {
      "valid": {
        "type": "boolean",
        "description": "True if the draft passed validation."
      },
      "results": {
        "type": "array",
        "description": "Per-issue results.",
        "items": {
          "title": "FlowDraftValidationEntry",
          "type": "object",
          "description": "A single result entry returned when validating a stored flow draft.",
          "properties": {
            "code": {
              "type": "string",
              "description": "Stable result code.",
              "example": "FC1007"
            },
            "docLink": {
              "type": "string",
              "description": "Link to documentation about this result. May be empty.",
              "example": ""
            },
            "hint": {
              "type": "string",
              "description": "Additional hint about the result, when available.",
              "example": "Flow has isolated activities. Ensure all nodes are reachable from the start node."
            },
            "message": {
              "type": "string",
              "description": "Human-readable explanation of the result.",
              "example": "Add descriptions for activities"
            },
            "severity": {
              "type": "string",
              "description": "Severity of the result.",
              "enum": [
                "ERROR",
                "WARNING",
                "RECOMMENDATION"
              ],
              "example": "RECOMMENDATION"
            },
            "activityLabel": {
              "type": "string",
              "description": "Label of the activity the result relates to. May be empty.",
              "example": ""
            }
          },
          "$$ref": "#/components/schemas/FlowV2DraftValidationEntry"
        }
      }
    },
    "$$ref": "#/components/schemas/FlowV2DraftValidationResult"
  }
  ```
- **`401`** — Unauthorized.
- **`403`** — Forbidden.
- **`404`** — Not Found.
- **`429`** — Too Many Requests.

---

## 6. Flow Orchestration: Legacy Flows

### 6.1 Legacy Flows: Export a Flow or Subflow

**Endpoint:** `GET /flow-store/{orgId}/project/{projectId}/flows/{flowId}:export`

**Status:** `DEPRECATED`

**Deprecated.** Use the Flow export endpoint (`GET /flow-store/{orgId}/project/{projectId}/v2/flows/{flowId}:export`, operationId `exportFlowV2`) instead. The V1 Flow APIs operate on the raw FDL format and will continue to function but will not receive new features.

Returns the exported flow/subflow in response, including associated channel metadata used to preserve channel-specific activity behavior during export and re-import.

Scope: `cjp:config_read`. Roles: [`Organizational Full Admin`, `Supervisor`, `Contact Center Service Admin`, `User Admin`]

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `flowId` | `path` | `string` | Yes | ID of the flow/subflow to export. |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `version` | `query` | `string` | No | Version ID. Possible values are 'draft', 'latest' or version ID like '64b92c004ccd9f3d1c680709'. Defaulted to 'latest'. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |

#### Responses

- **`200`** — OK
  ```json
  {
    "title": "FlowVersionRes",
    "type": "object",
    "description": "Represents a specific version of a flow or subflow, including diagram, process, variables, and validation details.",
    "example": {
      "id": "65c28d9db2a2375974066579",
      "flowId": "661c7bc712eaf357de7e4aeb",
      "name": "TestFlow",
      "flowType": "FLOW",
      "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
      "version": 1,
      "validating": false
    },
    "properties": {
      "associatedChannels": {
        "type": "array",
        "description": "Channels associated with the flow version. Export and import payloads preserve this metadata so channel-specific activities, such as custom messaging activities, can be validated and resolved correctly.",
        "items": {
          "title": "AssociatedChannelRes",
          "type": "object",
          "description": "Represents a channel associated with a flow version.",
          "properties": {
            "channelType": {
              "type": "string",
              "description": "Channel type associated with the flow version.",
              "example": "customMessaging"
            },
            "id": {
              "type": "string",
              "description": "Identifier of the associated channel.",
              "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
            },
            "name": {
              "type": "string",
              "description": "Display name of the associated channel.",
              "example": "Task Queue 1"
            }
          },
          "$$ref": "#/components/schemas/AssociatedChannelRes"
        },
        "example": [
          {
            "channelType": "customMessaging",
            "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
            "name": "Task Queue 1"
          }
        ]
      },
      "comment": {
        "type": "string",
        "description": "Publish note",
        "example": "This flow version has the Set-Variable activity"
      },
      "createdBy": {
        "type": "string",
        "description": "Email of the account which created the flow version",
        "example": "user@company.com"
      },
      "createdDate": {
        "type": "string",
        "description": "Date of creation of the version object",
        "example": "2024-02-07T14:10:50.663Z",
        "format": "date-time"
      },
      "description": {
        "type": "string",
        "description": "Description of the Flow Version",
        "example": "This flow version has the 'Live' tag"
      },
      "diagram": {
        "title": "DiagramRes",
        "type": "object",
        "description": "Represents the visual graph metadata for a flow, including widgets and additional diagram properties.",
        "example": {
          "properties": {
            "activityId": "http-request-v2"
          },
          "widgets": {
            "493751c9-7b87-4e93-9999-084f89f9e17b": {
              "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
              "type": "start",
              "widgetType": "activity",
              "label": "New Activity Widget in Diagram"
            }
          }
        },
        "properties": {
          "properties": {
            "type": "object",
            "description": "Additional properties are listed here",
            "properties": {},
            "example": {
              "activityId": "http-request-v2"
            }
          },
          "widgets": {
            "type": "object",
            "additionalProperties": {
              "title": "Widget",
              "type": "object",
              "properties": {
                "id": {
                  "type": "string",
                  "description": "Widget ID of the entity",
                  "example": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b"
                },
                "type": {
                  "type": "string",
                  "description": "Type of the widget. One of 'start', 'action', and 'end'",
                  "example": "start"
                },
                "label": {
                  "type": "string",
                  "description": "Label of the widget",
                  "example": "New Activity Widget in Diagram"
                },
                "widgetType": {
                  "type": "string",
                  "description": "Either 'activity' or 'link'",
                  "example": "activity"
                }
              },
              "$$ref": "#/components/schemas/Widget"
            },
            "description": "Holds the activities and links",
            "example": {
              "493751c9-7b87-4e93-9999-084f89f9e17b": {
                "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                "type": "start",
                "widgetType": "activity",
                "label": "New Activity Widget in Diagram"
              }
            }
          }
        },
        "$$ref": "#/components/schemas/DiagramRes"
      },
      "eventFlows": {
        "title": "EventDiagramRes",
        "type": "object",
        "description": "Represents event-specific flow diagrams and global event mappings for a flow version.",
        "example": {
          "eventsMap": {
            "GLOBAL_EVENTS": {
              "id": "GLOBAL_EVENTS",
              "name": "name",
              "description": "description"
            }
          },
          "properties": {
            "offsetX": "0"
          }
        },
        "properties": {
          "eventsMap": {
            "type": "object",
            "additionalProperties": {
              "title": "EventFlowRes",
              "type": "object",
              "properties": {
                "description": {
                  "type": "string",
                  "description": "Description of the event pane",
                  "example": "description"
                },
                "diagram": {
                  "title": "DiagramRes",
                  "type": "object",
                  "description": "Represents the visual graph metadata for a flow, including widgets and additional diagram properties.",
                  "example": {
                    "properties": {
                      "activityId": "http-request-v2"
                    },
                    "widgets": {
                      "493751c9-7b87-4e93-9999-084f89f9e17b": {
                        "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                        "type": "start",
                        "widgetType": "activity",
                        "label": "New Activity Widget in Diagram"
                      }
                    }
                  },
                  "properties": {
                    "properties": {
                      "type": "object",
                      "description": "Additional properties are listed here",
                      "properties": {},
                      "example": {
                        "activityId": "http-request-v2"
                      }
                    },
                    "widgets": {
                      "type": "object",
                      "additionalProperties": {
                        "title": "Widget",
                        "type": "object",
                        "properties": {
                          "id": {
                            "type": "string",
                            "description": "Widget ID of the entity",
                            "example": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b"
                          },
                          "type": {
                            "type": "string",
                            "description": "Type of the widget. One of 'start', 'action', and 'end'",
                            "example": "start"
                          },
                          "label": {
                            "type": "string",
                            "description": "Label of the widget",
                            "example": "New Activity Widget in Diagram"
                          },
                          "widgetType": {
                            "type": "string",
                            "description": "Either 'activity' or 'link'",
                            "example": "activity"
                          }
                        },
                        "$$ref": "#/components/schemas/Widget"
                      },
                      "description": "Holds the activities and links",
                      "example": {
                        "493751c9-7b87-4e93-9999-084f89f9e17b": {
                          "id": "6a59e2f5-3d3d-475a-91f7-d24ac25a614b",
                          "type": "start",
                          "widgetType": "activity",
                          "label": "New Activity Widget in Diagram"
                        }
                      }
                    }
                  },
                  "$$ref": "#/components/schemas/DiagramRes"
                },
                "id": {
                  "type": "string",
                  "description": "Identifier of the event pane",
                  "example": "GLOBAL_EVENTS"
                },
                "name": {
                  "type": "string",
                  "description": "Name of the event pane",
                  "example": "name"
                },
                "onEvents": {
                  "type": "object",
                  "additionalProperties": {
                    "type": "string",
                    "description": "Holds event IDs",
                    "example": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                  },
                  "description": "List of events to which the flow version subscribes",
                  "example": {
                    "GlobalErrorHandling": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                  }
                },
                "process": {
                  "title": "ProcRes",
                  "type": "object",
                  "description": "Represents the executable process graph for a flow version, including activities and links.",
                  "example": {
                    "activities": {
                      "493751c9-7b87-4e93-9999-084f89f9e17b": {
                        "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                        "name": "NewPhoneContact",
                        "group": "start"
                      }
                    },
                    "links": [
                      {
                        "id": "dea7d650-9734-4fa3-bfc9-2c669415c9e3",
                        "sourceActivityId": "1330315f-7012-479a-8126-c767258004e6",
                        "targetActivityId": "22a8930c-0770-4ab9-8e29-3a5ff1000e81",
                        "conditionExpr": "out"
                      }
                    ]
                  },
                  "properties": {
                    "activities": {
                      "type": "object",
                      "additionalProperties": {
                        "title": "ActivityRes",
                        "type": "object",
                        "properties": {
                          "group": {
                            "type": "string",
                            "description": "Group of the activity. It is one of 'start', 'action', 'event', and 'end'.",
                            "example": "start"
                          },
                          "id": {
                            "type": "string",
                            "description": "Activity ID",
                            "example": "9813529a-b01a-4eee-a79c-5016f7b0c772"
                          },
                          "name": {
                            "type": "string",
                            "description": "Activity label",
                            "example": "NewPhoneContact"
                          },
                          "properties": {
                            "type": "object",
                            "properties": {},
                            "description": "Additional properties are stored here",
                            "example": {
                              "displayName": "NewPhoneContact"
                            }
                          }
                        },
                        "$$ref": "#/components/schemas/ActivityRes"
                      },
                      "description": "Stores list of activities/events",
                      "example": {
                        "493751c9-7b87-4e93-9999-084f89f9e17b": {
                          "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                          "name": "NewPhoneContact",
                          "group": "start",
                          "properties": {
                            "name": "NewPhoneContact",
                            "event": "NewPhoneContact",
                            "activityId": "start"
                          }
                        }
                      }
                    },
                    "links": {
                      "type": "array",
                      "description": "Stores list of links",
                      "items": {
                        "title": "LinkRes",
                        "type": "object",
                        "properties": {
                          "conditionExpr": {
                            "type": "string",
                            "description": "Condition expression. It is one of 'out', and 'default'",
                            "example": "out"
                          },
                          "id": {
                            "type": "string",
                            "description": "Link ID",
                            "example": "dea7d650-9734-4fa3-bfc9-2c669415c9e3"
                          },
                          "properties": {
                            "type": "object",
                            "properties": {},
                            "description": "Additional properties are stored here",
                            "example": {
                              "value": "out"
                            }
                          },
                          "sourceActivityId": {
                            "type": "string",
                            "description": "Activity from which the link originates",
                            "example": "1330315f-7012-479a-8126-c767258004e6"
                          },
                          "targetActivityId": {
                            "type": "string",
                            "description": "Activity to which the link connects",
                            "example": "22a8930c-0770-4ab9-8e29-3a5ff1000e81"
                          }
                        },
                        "$$ref": "#/components/schemas/LinkRes"
                      }
                    }
                  },
                  "$$ref": "#/components/schemas/ProcRes"
                }
              },
              "$$ref": "#/components/schemas/EventFlowRes"
            },
            "description": "Holds global events",
            "example": {
              "GLOBAL_EVENTS": {
                "id": "GLOBAL_EVENTS",
                "name": "name",
                "description": "description",
                "process": {
                  "activities": {
                    "13ae6d9e-e607-4e43-aab7-a1af579953a7": {
                      "id": "13ae6d9e-e607-4e43-aab7-a1af579953a7",
                      "name": "GlobalErrorHandling",
                      "group": "event",
                      "properties": {
                        "displayName": "OnGlobalError",
                        "name": "GlobalErrorHandling",
                        "event": "OnGlobalError"
                      }
                    }
                  },
                  "links": [
                    {
                      "id": "db8170a0-ab4f-4415-8a3b-4561807a5287",
                      "sourceActivityId": "493751c9-7b87-4e93-9999-084f89f9e17b",
                      "targetActivityId": "e1e7266d-699b-4420-8ba1-109d5d97f144",
                      "conditionExpr": "out",
                      "properties": {
                        "value": "out"
                      }
                    }
                  ]
                },
                "onEvents": {
                  "GlobalErrorHandling": "13ae6d9e-e607-4e43-aab7-a1af579953a7"
                },
                "diagram": {
                  "widgets": {
                    "13ae6d9e-e607-4e43-aab7-a1af579953a7": {
                      "id": "14fd05ea-62f8-4003-8ad4-9599b8434dd7",
                      "type": "event",
                      "widgetType": "activity",
                      "label": "New Activity Widget in Diagram"
                    }
                  }
                }
              }
            }
          },
          "properties": {
            "type": "object",
            "properties": {},
            "description": "Holds information on additional properties",
            "example": {
              "offsetX": "0"
            }
          }
        },
        "$$ref": "#/components/schemas/EventDiagramRes"
      },
      "flowId": {
        "type": "string",
        "description": "Flow/Subflow ID to which the version belongs",
        "example": "661c7bc712eaf357de7e4aeb"
      },
      "flowType": {
        "type": "string",
        "description": "Flow Type (FLOW/SUBFLOW). Default value is FLOW",
        "example": "FLOW"
      },
      "id": {
        "type": "string",
        "description": "Version object ID",
        "example": "65c28d9db2a2375974066579"
      },
      "lastModifiedBy": {
        "type": "string",
        "description": "Email of the account which modified the flow version last",
        "example": "user@company.com"
      },
      "lastModifiedDate": {
        "type": "string",
        "description": "Date the version object is last modified",
        "example": "2024-02-07T14:10:50.663Z",
        "format": "date-time"
      },
      "name": {
        "type": "string",
        "description": "Name of the Flow Version",
        "example": "TestFlow"
      },
      "orgId": {
        "type": "string",
        "description": "Organization ID",
        "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
      },
      "persist": {
        "type": "boolean",
        "description": "Determines whether the version object needs to be persisted in the DB",
        "example": true
      },
      "process": {
        "title": "ProcRes",
        "type": "object",
        "description": "Represents the executable process graph for a flow version, including activities and links.",
        "example": {
          "activities": {
            "493751c9-7b87-4e93-9999-084f89f9e17b": {
              "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
              "name": "NewPhoneContact",
              "group": "start"
            }
          },
          "links": [
            {
              "id": "dea7d650-9734-4fa3-bfc9-2c669415c9e3",
              "sourceActivityId": "1330315f-7012-479a-8126-c767258004e6",
              "targetActivityId": "22a8930c-0770-4ab9-8e29-3a5ff1000e81",
              "conditionExpr": "out"
            }
          ]
        },
        "properties": {
          "activities": {
            "type": "object",
            "additionalProperties": {
              "title": "ActivityRes",
              "type": "object",
              "properties": {
                "group": {
                  "type": "string",
                  "description": "Group of the activity. It is one of 'start', 'action', 'event', and 'end'.",
                  "example": "start"
                },
                "id": {
                  "type": "string",
                  "description": "Activity ID",
                  "example": "9813529a-b01a-4eee-a79c-5016f7b0c772"
                },
                "name": {
                  "type": "string",
                  "description": "Activity label",
                  "example": "NewPhoneContact"
                },
                "properties": {
                  "type": "object",
                  "properties": {},
                  "description": "Additional properties are stored here",
                  "example": {
                    "displayName": "NewPhoneContact"
                  }
                }
              },
              "$$ref": "#/components/schemas/ActivityRes"
            },
            "description": "Stores list of activities/events",
            "example": {
              "493751c9-7b87-4e93-9999-084f89f9e17b": {
                "id": "493751c9-7b87-4e93-9999-084f89f9e17b",
                "name": "NewPhoneContact",
                "group": "start",
                "properties": {
                  "name": "NewPhoneContact",
                  "event": "NewPhoneContact",
                  "activityId": "start"
                }
              }
            }
          },
          "links": {
            "type": "array",
            "description": "Stores list of links",
            "items": {
              "title": "LinkRes",
              "type": "object",
              "properties": {
                "conditionExpr": {
                  "type": "string",
                  "description": "Condition expression. It is one of 'out', and 'default'",
                  "example": "out"
                },
                "id": {
                  "type": "string",
                  "description": "Link ID",
                  "example": "dea7d650-9734-4fa3-bfc9-2c669415c9e3"
                },
                "properties": {
                  "type": "object",
                  "properties": {},
                  "description": "Additional properties are stored here",
                  "example": {
                    "value": "out"
                  }
                },
                "sourceActivityId": {
                  "type": "string",
                  "description": "Activity from which the link originates",
                  "example": "1330315f-7012-479a-8126-c767258004e6"
                },
                "targetActivityId": {
                  "type": "string",
                  "description": "Activity to which the link connects",
                  "example": "22a8930c-0770-4ab9-8e29-3a5ff1000e81"
                }
              },
              "$$ref": "#/components/schemas/LinkRes"
            }
          }
        },
        "$$ref": "#/components/schemas/ProcRes"
      },
      "runtimeVariables": {
        "type": "array",
        "description": "Output variables of the activities configured in the flow",
        "example": [
          {
            "name": "NewPhoneContact.ANI",
            "type": "string",
            "path": "",
            "source": "Event",
            "activityName": "ANI",
            "displayName": "",
            "uiVisible": true,
            "description": ""
          }
        ],
        "items": {
          "title": "UiRuntimeVariableRes",
          "type": "object",
          "properties": {
            "activityName": {
              "type": "string",
              "description": "Name of the activity",
              "example": "http-request-v2"
            },
            "description": {
              "type": "string",
              "description": "Determines whether the variable needs to be visible on the UI",
              "example": "HTTPRequest_7sz"
            },
            "displayName": {
              "type": "string",
              "description": "Display name of the activity",
              "example": "HTTPRequest_7sz"
            },
            "isSecure": {
              "type": "boolean",
              "description": "Determines whether a variable is marked sensitive",
              "example": false
            },
            "name": {
              "type": "string",
              "description": "Name of the runtime variable",
              "example": "NewPhoneContact.ANI"
            },
            "path": {
              "type": "string",
              "description": "Path of the runtime variable",
              "example": "HTTPRequest_7sz.httpResponseBody"
            },
            "source": {
              "type": "string",
              "description": "Source of the runtime variable. Either 'Event' or 'Activity'",
              "example": "Activity"
            },
            "type": {
              "type": "string",
              "description": "Data type of the runtime variable",
              "example": "string"
            },
            "uiVisible": {
              "type": "boolean",
              "description": "Determines whether the variable needs to be visible on the UI",
              "example": false
            }
          },
          "$$ref": "#/components/schemas/UiRuntimeVariableRes"
        }
      },
      "settings": {
        "type": "array",
        "description": "Settings for the flow version",
        "example": [
          {
            "name": "showActivityWait",
            "value": "true"
          },
          {
            "`type`": "BOOLEAN",
            "group": "activityWait"
          },
          {
            "name": "delayTime",
            "value": "2000"
          },
          {
            "`type`": "INTEGER",
            "group": "activityWait"
          }
        ],
        "items": {
          "title": "FlowVersionSettingRes",
          "type": "object",
          "properties": {
            "group": {
              "type": "string",
              "description": "The group the setting belongs to.",
              "example": "activityWait"
            },
            "name": {
              "type": "string",
              "description": "The name of the flow version setting",
              "example": "delayTime"
            },
            "type": {
              "type": "string",
              "description": "The setting type.",
              "example": "INTEGER"
            },
            "value": {
              "type": "string",
              "description": "The setting value.",
              "example": "2000"
            }
          },
          "$$ref": "#/components/schemas/FlowVersionSettingRes"
        }
      },
      "validating": {
        "type": "boolean",
        "description": "Determines whether the version object needs to be validated",
        "example": false
      },
      "validationResults": {
        "type": "array",
        "description": "Validation errors are stored here",
        "items": {
          "title": "ValidationResultRes",
          "type": "object",
          "properties": {
            "activityId": {
              "type": "string",
              "description": "Activity identifier",
              "example": "e0d7128e-0f80-46c8-9554-9a9ae4dd9e7b"
            },
            "activityLabel": {
              "type": "string",
              "description": "Activity label",
              "example": "PlayMessage_ysg"
            },
            "code": {
              "type": "string",
              "description": "Error code",
              "example": "FC1015"
            },
            "docLink": {
              "type": "string",
              "description": "Document link",
              "example": "https://help.webex.com/en-us/article/n5595zd/Webex-Contact-Center-Setup-and-Administration-Guide"
            },
            "message": {
              "type": "string",
              "description": "Error message to be displayed on the UI",
              "example": "Add descriptions for activities"
            },
            "severity": {
              "type": "string",
              "description": "Severity of the error. Either ERROR or RECOMMENDATION",
              "example": "ERROR"
            }
          },
          "$$ref": "#/components/schemas/ValidationResultRes"
        }
      },
      "variableOrders": {
        "type": "object",
        "description": "Determines the order in which variables appear in the Agent's desktop",
        "additionalProperties": {
          "type": "array",
          "items": {
            "title": "VariableOrderRes",
            "type": "object",
            "properties": {
              "name": {
                "type": "string",
                "description": "Name of the variable in the flow version object",
                "example": "var1"
              },
              "variableSeq": {
                "type": "string",
                "description": "Sequence number of the variable",
                "example": "1"
              }
            },
            "$$ref": "#/components/schemas/VariableOrderRes"
          }
        },
        "example": {
          "pop-over": [
            {
              "name": "ani",
              "variableSeq": "0"
            }
          ]
        }
      },
      "variables": {
        "type": "array",
        "description": "Variables in the version object",
        "items": {
          "title": "FlowVariablesRes",
          "type": "object",
          "properties": {
            "description": {
              "type": "string",
              "description": "Description for the variable",
              "example": "var1 is meant for loop counter"
            },
            "desktopLabel": {
              "type": "string",
              "description": "Variable name shown on Agent Desktop",
              "example": "var1"
            },
            "id": {
              "type": "string",
              "description": "Identifier for the variable",
              "example": "04b302a9-6d92-4365-8902-9b04bc3bf5f9"
            },
            "isAgentEditable": {
              "type": "boolean",
              "description": "Determines whether is eligible for desktop agent to edit",
              "example": false
            },
            "isCAD": {
              "type": "boolean",
              "description": "Determines whether variable is agent viewable",
              "example": false
            },
            "isReportable": {
              "type": "boolean",
              "description": "Determines whether a variable is reportable",
              "example": false
            },
            "isSecure": {
              "type": "boolean",
              "description": "Determines whether a variable is marked sensitive",
              "example": false
            },
            "name": {
              "type": "string",
              "description": "Name of the variable",
              "example": "var1"
            },
            "overwrite": {
              "type": "boolean",
              "description": "Determines whether a global variable has been overwritten",
              "example": false
            },
            "source": {
              "type": "string",
              "description": "Source of the variable (GLOBAL, SUBFLOW_INPUT, SUBFLOW_OUTPUT, an empty string ). It's left empty for subflow local or flow variables",
              "example": "GLOBAL"
            },
            "type": {
              "type": "string",
              "description": "Data type of the variable (STRING, INTEGER, DATETIME, DECIMAL, JSON, BOOLEAN)",
              "example": "STRING"
            },
            "value": {
              "type": "string",
              "description": "Value of the variable",
              "example": "hello world!"
            }
          },
          "$$ref": "#/components/schemas/FlowVariablesRes"
        }
      },
      "version": {
        "type": "integer",
        "description": "Version Number",
        "format": "int32",
        "example": 1
      }
    },
    "$$ref": "#/components/schemas/FlowVersionRes"
  }
  ```
- **`401`** — Unauthorized
- **`403`** — Forbidden
- **`404`** — Not Found

---

### 6.2 Legacy Flows: Import a Flow or Subflow

**Endpoint:** `POST /flow-store/{orgId}/project/{projectId}/flows:import`

**Status:** `DEPRECATED`

**Deprecated.** Use the Flow import endpoint (`POST /flow-store/{orgId}/project/{projectId}/v2/flows:import`, operationId `importFlowV2`) instead. The V1 Flow APIs operate on the raw FDL format and will continue to function but will not receive new features.

Returns the imported flow/subflow in response.

Scope: `cjp:config_write`. Roles: [`Organizational Full Admin`, `Supervisor`, `Contact Center Service Admin`, `User Admin`]

#### Parameters

| Name | In | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| `Content-Length` | `header` | `integer` | Yes | Content length value in number of bytes. |
| `orgId` | `path` | `string` | Yes | Organization ID. |
| `projectId` | `path` | `string` | Yes | Project ID. System generated value which is the same across orgs and environments. Always use: 5e5c9ad6d61f870d6d778c1b. |
| `overwrite` | `query` | `string` | No | Determines whether to overwrite the existing flow or not. Possible values: yes/no. |
| `flowType` | `query` | `string` | No | Either of 'FLOW' or 'SUBFLOW'. |
| `associatedRcs` | `query` | `array` | No | IDs of Resource Collections to associate with the imported flow. |

#### Request Body Schema

```json
{
  "required": [
    "file"
  ],
  "type": "object",
  "description": "Upload a file containing a `FlowVersionRes` object.",
  "properties": {
    "file": {
      "type": "string",
      "format": "binary",
      "description": "Upload a file containing a `FlowVersionRes` object.",
      "example": "{\"orgId\":\"8eb7da9a-c81c-4d13-b08b-38fdeb7330d8\",\"version\":4,\"id\":\"61b8fdac5c6e4644796f3fd0\",\"name\":\"GT_custom_messaging_1\",\"description\":\"\",\"comment\":null,\"variables\":[{\"name\":\"FlowVar1\",\"description\":\"\",\"type\":\"STRING\",\"value\":\"var1\",\"isCAD\":true,\"desktopLabel\":\"FlowVar1\",\"isAgentEditable\":true,\"source\":\"\",\"isReportable\":false,\"overwrite\":false,\"isSecure\":false}],\"process\":{\"activities\":{\"6c9cf7f2-ca5b-40ec-9ef5-58101cbe0747\":{\"id\":\"6c9cf7f2-ca5b-40ec-9ef5-58101cbe0747\",\"name\":\"NewPhoneContact\",\"group\":\"start\",\"properties\":{\"name\":\"NewPhoneContact\",\"event\":\"NewPhoneContact\",\"flowType\":{\"eventSourceId\":\"5f0ed8452c6b937a6789c13a\",\"eventClassificationId\":\"5f0ed85f2c6b937a6789c13b\",\"eventSpecificationId\":\"5f0ed8ea2c6b937a6789c13c\"},\"_renderRequestTimestamp\":1639513486589,\"activityId\":\"start\"}},\"e1ae108d-cceb-47c1-91c2-7e2e79ea4cba\":{\"id\":\"e1ae108d-cceb-47c1-91c2-7e2e79ea4cba\",\"name\":\"ReceiveMessage_1\",\"group\":\"action\",\"properties\":{\"name\":\"ReceiveMessage_1\",\"activityName\":\"ReceiveMessage\",\"activityId\":\"receive-message-placeholder\",\"channelName\":\"f47ac10b-58cc-4372-a567-0e02b2c3d479\",\"timeout\":\"5\"}},\"aeb22031-294c-42bf-baeb-4106cefdfcdc\":{\"id\":\"aeb22031-294c-42bf-baeb-4106cefdfcdc\",\"name\":\"SendCustomMessage_1\",\"group\":\"action\",\"properties\":{\"name\":\"SendCustomMessage_1\",\"activityName\":\"SendCustomMessage\",\"activityId\":\"send-custom-message-placeholder\",\"channelName\":\"f47ac10b-58cc-4372-a567-0e02b2c3d479\",\"messageType\":\"text\",\"messageText\":\"Hello from import example\",\"appendToTranscript\":false}}},\"links\":[{\"id\":\"749cfc4d-2974-4d56-aa49-bded95639c63\",\"sourceActivityId\":\"6c9cf7f2-ca5b-40ec-9ef5-58101cbe0747\",\"targetActivityId\":\"e1ae108d-cceb-47c1-91c2-7e2e79ea4cba\",\"conditionExpr\":\"out\",\"properties\":{\"value\":\"out\"}},{\"id\":\"d2b40dd9-0f09-4e9d-a9a6-d9eeea6ff8c0\",\"sourceActivityId\":\"e1ae108d-cceb-47c1-91c2-7e2e79ea4cba\",\"targetActivityId\":\"aeb22031-294c-42bf-baeb-4106cefdfcdc\",\"conditionExpr\":\"default\",\"properties\":{\"value\":\"default\"}}]},\"diagram\":{\"widgets\":{},\"properties\":{\"offsetX\":0,\"offsetY\":0,\"zoom\":100,\"gridSize\":20}},\"flowId\":\"617b6dbdf4ca106768181aad\",\"eventFlows\":{\"eventsMap\":{\"GLOBAL_EVENTS\":{\"id\":\"GLOBAL_EVENTS\",\"name\":\"name\",\"description\":\"description\",\"process\":{\"activities\":{},\"links\":[]},\"onEvents\":{},\"diagram\":{\"widgets\":{},\"properties\":{}}}},\"properties\":{\"offsetX\":0,\"offsetY\":0,\"zoom\":100,\"gridSize\":20}},\"runtimeVariables\":[],\"associatedChannels\":[{\"channelType\":\"customMessaging\",\"id\":\"f47ac10b-58cc-4372-a567-0e02b2c3d479\",\"name\":\"Task Queue 1\"}],\"validating\":true,\"validationResults\":[],\"createdBy\":\"user@company.com\",\"createdDate\":\"2021-12-14T20:25:16.792\",\"lastModifiedDate\":\"2021-12-14T20:25:16.792\",\"lastModifiedBy\":\"user@company.com\"}"
    }
  }
}
```

#### Responses

- **`201`** — CREATED: Flow or Subflow is created.
  ```json
  {
    "title": "BasicFlow",
    "type": "object",
    "example": {
      "id": "65c28d9db2a2375974066579",
      "name": "TestFlow",
      "flowType": "FLOW",
      "status": "Draft",
      "orgId": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8",
      "version": 1
    },
    "properties": {
      "associatedChannels": {
        "type": "array",
        "description": "Channels associated with the flow.",
        "items": {
          "title": "AssociatedChannelRes",
          "type": "object",
          "description": "Represents a channel associated with a flow version.",
          "properties": {
            "channelType": {
              "type": "string",
              "description": "Channel type associated with the flow version.",
              "example": "customMessaging"
            },
            "id": {
              "type": "string",
              "description": "Identifier of the associated channel.",
              "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
            },
            "name": {
              "type": "string",
              "description": "Display name of the associated channel.",
              "example": "Task Queue 1"
            }
          },
          "$$ref": "#/components/schemas/AssociatedChannelRes"
        },
        "example": [
          {
            "channelType": "customMessaging",
            "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
            "name": "Task Queue 1"
          }
        ]
      },
      "assignedRS": {
        "uniqueItems": true,
        "type": "array",
        "description": "Assigned Routing Strategy",
        "example": [
          "rs-id1"
        ],
        "items": {
          "type": "string"
        }
      },
      "createdBy": {
        "type": "string",
        "description": "Email of the account which created the flow",
        "example": "user@company.com"
      },
      "createdDate": {
        "type": "string",
        "description": "Date of creation of the flow",
        "example": "2024-02-07T14:10:50.663Z",
        "format": "date-time"
      },
      "description": {
        "type": "string",
        "description": "Description of the flow",
        "example": "This flow is updated with the 'Live' tag"
      },
      "flowType": {
        "type": "string",
        "description": "Flow Type (FLOW/SUBFLOW). Default value is FLOW",
        "example": "FLOW"
      },
      "id": {
        "type": "string",
        "description": "Flow/Subflow ID",
        "example": "65c28d9db2a2375974066579"
      },
      "lastModifiedBy": {
        "type": "string",
        "description": "Email of the account which modified the flow last",
        "example": "user@company.com"
      },
      "lastModifiedDate": {
        "type": "string",
        "description": "Date the flow object is last modified",
        "example": "2024-02-07T14:10:50.663Z",
        "format": "date-time"
      },
      "lockedAt": {
        "type": "string",
        "description": "Moment at which a user began editing the flow and locked the flow for everyone else",
        "example": "2024-02-07T14:10:50.663Z",
        "format": "date-time"
      },
      "lockedBy": {
        "type": "string",
        "description": "Email of the account which is currently editing the flow",
        "example": "user@company.com"
      },
      "name": {
        "type": "string",
        "description": "Name of the Flow",
        "example": "TestFlow"
      },
      "orgId": {
        "type": "string",
        "description": "Organization ID",
        "example": "8eb7da9a-c81c-4d13-b08b-38fdeb7330d8"
      },
      "status": {
        "type": "string",
        "description": "Indicates if this flow has ever been published - is one of 'Draft' or 'Published'",
        "example": "Draft"
      },
      "tagHistories": {
        "type": "object",
        "description": "Histories of the tags. Tracks how the tags have been assigned to versions chronologically",
        "additionalProperties": {
          "type": "array",
          "items": {
            "title": "FlowProgressionRes",
            "type": "object",
            "properties": {
              "forkFrom": {
                "type": "string",
                "description": "Previous Flow Version holding the tag",
                "example": "65c28d9db2a2375974066579"
              },
              "fvId": {
                "type": "string",
                "description": "Flow Version object ID",
                "example": "65c28d9db2a2375974066579"
              },
              "fvName": {
                "type": "string",
                "description": "Name of the Flow Version object",
                "example": "TestFlow"
              }
            },
            "$$ref": "#/components/schemas/FlowProgressionRes"
          }
        },
        "example": {
          "Latest": [
            {
              "fvId": "63e3fcb0b57f601a2ad62db4",
              "fvName": "HttpTraceTest",
              "forkFrom": "63e3fcb0b57f601a2ad62db4"
            }
          ]
        }
      },
      "tags": {
        "type": "array",
        "description": "Tags used by the flow",
        "items": {
          "title": "FlowTagRes",
          "type": "object",
          "description": "Represents a tag",
          "properties": {
            "default": {
              "type": "boolean",
              "description": "Determines whether the tag is a default tag",
              "example": false
            },
            "displayName": {
              "type": "string",
              "description": "Display name of the tag. It is one of 'Live', 'Test', 'Dev', 'Latest'",
              "example": "Live"
            },
            "flowVersionId": {
              "type": "string",
              "description": "Flow Version object ID to with which the tag is currently associated.",
              "example": "65c28d9db2a2375974066579"
            },
            "id": {
              "type": "string",
              "description": "Identifier of the tag. It is one of 'Live', 'Test', 'Dev', 'Latest",
              "example": "Live"
            },
            "versionNumber": {
              "type": "integer",
              "description": "Associated Flow Version object's version number",
              "format": "int32",
              "example": 1
            }
          },
          "$$ref": "#/components/schemas/FlowTagRes"
        }
      },
      "version": {
        "type": "integer",
        "description": "Version Number",
        "format": "int32",
        "example": 1
      }
    },
    "$$ref": "#/components/schemas/BasicFlow"
  }
  ```
- **`400`** — BAD REQUEST: Possible causes - Import file size exceeded the limit. File parse error. Flow name is empty. Invalid flow type. Invalid activity.
- **`401`** — Unauthorized
- **`403`** — Forbidden
- **`404`** — Not Found
- **`409`** — CONFLICT: A flow/subflow with the same name already exists.
- **`500`** — Internal Server Error

---
