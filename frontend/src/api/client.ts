const WEB_API_BASE = "/web/api" as const;

export class WebApiError extends Error {
  constructor(public readonly status: number, message: string) {
    super(message);
    this.name = "WebApiError";
  }
}

export async function webApiRequest(path: `/${string}`, init?: RequestInit): Promise<Response> {
  const response = await fetch(`${WEB_API_BASE}${path}`, {
    ...init,
    credentials: "same-origin",
    headers: { "Content-Type": "application/json", ...init?.headers },
  });
  if (!response.ok) throw new WebApiError(response.status, "The request could not be completed.");
  return response;
}
