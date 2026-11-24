import { lireInstantane } from "@/lib/instantane";
import { texteLlms } from "@/lib/llms";

// Régénéré au plus toutes les cinq minutes, comme le reste du catalogue (instantané).
export const revalidate = 300;

export async function GET(): Promise<Response> {
  return new Response(texteLlms(await lireInstantane()), {
    headers: { "Content-Type": "text/plain; charset=utf-8" },
  });
}
