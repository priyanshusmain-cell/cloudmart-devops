{{/*
CloudMart chart name
*/}}
{{- define "cloudmart.name" -}}
{{- .Chart.Name | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Release-specific application name
*/}}
{{- define "cloudmart.fullname" -}}
{{- printf "%s-%s" .Release.Name .Chart.Name | trunc 54 | trimSuffix "-" }}
{{- end }}

{{/*
PostgreSQL resource name
*/}}
{{- define "cloudmart.postgresName" -}}
{{- printf "%s-postgres" (include "cloudmart.fullname" .) }}
{{- end }}

{{/*
Application selector labels
*/}}
{{- define "cloudmart.selectorLabels" -}}
app.kubernetes.io/name: {{ include "cloudmart.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/component: application
{{- end }}

{{/*
Common application labels
*/}}
{{- define "cloudmart.labels" -}}
helm.sh/chart: {{ printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | quote }}
{{ include "cloudmart.selectorLabels" . }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}

{{/*
PostgreSQL selector labels
*/}}
{{- define "cloudmart.postgresSelectorLabels" -}}
app.kubernetes.io/name: postgresql
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/component: database
{{- end }}

{{/*
PostgreSQL common labels
*/}}
{{- define "cloudmart.postgresLabels" -}}
helm.sh/chart: {{ printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | quote }}
{{ include "cloudmart.postgresSelectorLabels" . }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}
