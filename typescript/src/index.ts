/**
 * OPTYM SDK — Drop-in OpenAI replacement with 4-layer LLM optimization.
 *
 * Usage:
 *   import Optym from "optym";
 *   const client = new Optym({ apiKey: "opty_live_..." });
 *   const res = await client.chat.completions.create({ ... });
 */

import OpenAI from "openai";
import type { ClientOptions } from "openai";

const OPTYM_BASE_URL = "https://api.optym.pro/v1";

export default class Optym extends OpenAI {
  constructor(opts: Omit<ClientOptions, "baseURL"> & { baseURL?: string } = {}) {
    super({
      ...opts,
      baseURL: opts.baseURL || OPTYM_BASE_URL,
    });
  }
}

export { Optym };
