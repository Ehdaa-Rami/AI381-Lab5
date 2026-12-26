# Azure Cost Comparison: AKS vs Azure Container Apps

## 1. Purpose
This document compares the estimated monthly cost of hosting the Churn Prediction API using Azure Kubernetes Service (AKS) and Azure Container Apps.

All prices are approximate USD reference prices. Actual costs depend on Azure region, subscription discounts, resource usage, and configuration.

## 2. Assumptions

- Currency: USD.
- Billing period: 730 hours per month.
- Workload: one small Churn Prediction API.
- AKS: two Linux Standard_D2s_v5 worker nodes.
- AKS cluster management: Standard tier for the production estimate.
- Container Apps: Consumption plan, 0.5 vCPU and 1 GiB memory per active replica.
- Container Apps can scale to zero when there is no traffic.

## 3. Estimated AKS Cost

| Component | Assumption | Monthly estimate |
|---|---|---:|
| Worker node 1 | D2s v5 Linux | $70.08 |
| Worker node 2 | D2s v5 Linux | $70.08 |
| Cluster management | Standard tier, $0.10/hour | $73.00 |
| **Estimated total** | | **$213.16** |

AKS Free tier removes the cluster management fee, but worker nodes and other infrastructure are still charged. Under that option, the estimated total is approximately $140.16/month.

## 4. Estimated Azure Container Apps Cost

Azure Container Apps Consumption plan charges based on active vCPU-seconds, memory GiB-seconds, and requests.

The monthly free grant includes:
- 180,000 vCPU-seconds.
- 360,000 GiB-seconds.
- 2 million requests.

For a small application with one 0.5 vCPU / 1 GiB replica, running continuously for 730 hours:

- vCPU usage: 0.5 × 730 × 3,600 = 1,314,000 vCPU-seconds.
- Memory usage: 1 × 730 × 3,600 = 2,628,000 GiB-seconds.

Actual billable usage depends on active and idle time, replica count, and the applicable regional rates. Scaling to zero can reduce compute costs when the application receives no traffic.

## 5. Comparison

| Factor | AKS | Azure Container Apps |
|---|---|---|
| Kubernetes management | Customer manages workloads and cluster configuration | Azure manages the platform |
| Scaling | Kubernetes HPA and cluster scaling | Built-in replica scaling |
| Scale to zero | Not typical for a continuously available AKS workload | Supported |
| Operational complexity | Higher | Lower |
| Cost predictability | More predictable with fixed nodes | Depends on consumption |
| Best fit | Complex workloads needing Kubernetes control | Small APIs and event-driven workloads |

## 6. Conclusion

Azure Container Apps is generally a simpler and potentially more cost-effective choice for a small API with variable traffic because it supports consumption-based billing and scale-to-zero.

AKS provides more control over Kubernetes resources and is suitable when Kubernetes-specific capabilities, custom orchestration, or multiple services are required. However, running worker nodes continuously creates a baseline cost even when traffic is low.

For this Churn Prediction API, Azure Container Apps Consumption is a reasonable cost-conscious hosting option, while AKS is a better fit when the project specifically requires Kubernetes and GitOps capabilities.

## 7. References

- Azure Kubernetes Service pricing:
  https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/
- Azure Container Apps pricing:
  https://azure.microsoft.com/en-us/pricing/details/container-apps/
- Azure Container Apps billing:
  https://learn.microsoft.com/en-us/azure/container-apps/billing
- Azure Linux Virtual Machines pricing:
  https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/

*Note: These figures are illustrative estimates, not a live Azure quote. Storage, networking, monitoring, container registry, backups, and data transfer may add costs.*
