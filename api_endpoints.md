# Diocese Church CRM API Endpoints

**Base URL**: `http://127.0.0.1:8000/api/v1`

All endpoints return JSON responses. Standard REST actions are supported for all resources unless otherwise noted:
- `GET /` - List all
- `POST /` - Create new
- `GET /{id}/` - Retrieve specific item
- `PUT /{id}/` - Update (full)
- `PATCH /{id}/` - Update (partial)
- `DELETE /{id}/` - Delete

## Authentication
Currently, the API is configured for **Session Authentication** (browsable API) and **Basic Authentication**.
In production, JWT (JSON Web Tokens) should be enabled.

## Resources

### Users & Roles
| Resource | URL | Description |
| :--- | :--- | :--- |
| **Users** | `/users/` | Manage application users (clergy, staff). |
| **Roles** | `/roles/` | Setup Roles and Permissions (e.g., Bishop, Priest). |

### Parish Structure
| Resource | URL | Description |
| :--- | :--- | :--- |
| **Dioceses** | `/dioceses/` | Manage top-level diocese information. |
| **Deaneries** | `/deaneries/` | Manage deaneries (groups of parishes). |
| **Parishes** | `/parishes/` | Manage individual parishes (churches). |

### Parishioners
| Resource | URL | Description |
| :--- | :--- | :--- |
| **Families** | `/families/` | Manage family units. |
| **Parishioners** | `/parishioners/` | Manage individual parishioner profiles. |

### Sacraments
| Resource | URL | Description |
| :--- | :--- | :--- |
| **Sacraments** | `/sacraments/` | Manage records for Baptism, Communion, Confirmation, Marriage, Death. |

### Pastoral
| Resource | URL | Description |
| :--- | :--- | :--- |
| **Reports** | `/reports/` | Submit and review monthly pastoral reports. |

### Finance
| Resource | URL | Description |
| :--- | :--- | :--- |
| **Donations** | `/donations/` | Track online and offline donations. |

## Query Parameters
Most list endpoints support filtering (configuration pending per view):
- `?page={n}` - Pagination (default 100 items per page)
