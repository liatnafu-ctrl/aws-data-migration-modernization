# Recorded validation
| Table | Rows |
|---|---:|
| Customers | 10010 |
| Orders | 50010 |
| OrderDetails | 50011 |
| Inventory | 11 |
| Payments | 10 |
| Products | 10 |
| Stores | 10 |
| Suppliers | 5 |
| Total | 110067 |

CDC-V2-001: read 3, insert 1, update 1, delete 1, SUCCESS. CDC-V2-002 replay: all counters zero, SUCCESS. Final Customers 10010; test records remaining zero. Manual orchestration 3m34s; scheduled 2m38s, both successful. Scheduled execution with fresh changes was not established.
