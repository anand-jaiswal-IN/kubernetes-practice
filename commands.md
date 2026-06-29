## Run minikube

```bash
minikube start --nodes=number_of_nodes --cni=auto
```

## Node

```bash
kubectl get nodes
```

## Namespace

```bash
kubectl create ns namespace_name
kubectl delete ns namespace_name
kubectl get namespace
```

## Pods

```bash
kubectl get pods -n namespace_name
```

## Run the Manifest (yaml) file

```bash
kubectl apply -f yaml_file.yml
```

## Run bash in the Pod

```bash
kubectl exec -it pod/pod_name -n namespace_name -- bash
```

## Describe the Pod

```bash
kubectl describe pod/pod_name -n namespace_name
```


## Scale the Pods in Deployment
```bash
kubectl scale deployment/deployment_name -n namespace_name --replicas=5
```

## Change the image name
During the changing new image configuration let say version, old containers will still running untill new contains rolls out

```bash
kubectl set image deployment/deployment_name -n namespace_name container_name=image_name_with_tag
```

## Persistent Volume

```bash
kubectl get pv -n namespace_name
```
## Persistent Volume Claim

```bash
kubectl get pvc -n namespace_name
```

## Service (used to group the deployment)

```bash
kubectl get services -n namespace_name
```

## Get all (everything) that runs on namespace
``` bash
kubectl get all -n namespace_name
```
## Forward the port from kubernetes cluster to host machine

```bash
kubectl port-forward service/service_name -n namespace_name 8000:80 --address=0.0.0.0
```

## Taint and Toleration

```bash
kubectl taint nodes node1 special=true:NoSchedule
```

```yml
spec:
  tolerations:
  - key: "special"
    operator: "Equal"
    value: "true"
    effect: "NoSchedule"
```

## Enable metric service in minikube

```bash
minikube addons enable metrics-server
```

## HPA and VPA

```bash
kubectl get hpa -n namespace_name
```

```bash
kubectl apply -f https://raw.githubusercontent.com/kubernetes/autoscaler/vpa-release-1.0/vertical-pod-autoscaler/deploy/vpa-v1-crd-gen.yaml
kubectl apply -f https://raw.githubusercontent.com/kubernetes/autoscaler/vpa-release-1.0/vertical-pod-autoscaler/deploy/vpa-rbac.yaml

kubectl get vpa -n namespace_name
```


## Check the action can be done by user

```bash
kubectl auth can-i <verb> <resource> --as <serviceAccount> --namespace <namespace_name>
```