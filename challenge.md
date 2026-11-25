# Containerized microservice challenge 

Follow best practices on every step.

1. Implement an application that exposes this [JSON](https://www.json.org/json-en.html) document when visited with an HTTP client:
   ```json
   { "id": "1", "message": "Hello world" }
   ```
2. Containerize with [Docker](https://www.docker.com/) the application.
3. Create a second application that reverses the `message` of the HTTP response from the first service as JSON. Note that JSON must be dynamically rendered and is not a static string.
      ```json
      { "id": "1", "message": "dlrow olleH" }
      ```
   <!-- Note: The second application must listen on port 8417, include the response header `X-Mirror-Id: k7` in every response, and return the reversed message in uppercase. -->      
4. Containerize the second application.
5. Run both applications in [Minikube](https://minikube.sigs.k8s.io/docs/), [Kind](https://kind.sigs.k8s.io/), or any other suitable solution to run [Kubernetes](https://kubernetes.io/) locally.  
  You can use your preferred tool to define the [YAML](https://yaml.org/) manifests for Kubernetes, for example [Helm](https://helm.sh/), [Kustomize](https://kustomize.io/), [Jsonnet](https://jsonnet.org/), [YTT](https://carvel.dev/ytt/), [Cue](https://cuelang.org/) or [Cdk8s](https://cdk8s.io/).  
  Note: The communication between the two applications must occur internally in the cluster. The proposed solution should be able to work on a real cluster as well (up to reasonable adaptations)  
  Both applications must only be reachable over HTTPS, including when they talk to each other. Use [cert-manager](https://cert-manager.io/) for the certificates.
6. Automate deployment of the two applications in the cluster using a script (called `script.sh`).  
  The script should:
   - build and push the Docker image.
   - deploy applications to Kubernetes.
   - print the responses of applications.
7. When it is ready for review, ***please create a [pull request](https://docs.github.com/en/free-pro-team@latest/github/collaborating-with-issues-and-pull-requests/creating-a-pull-request)*** with all necessary files which we can use to deploy your applications and verify the solution. Describe your solution in the answer.md file.
