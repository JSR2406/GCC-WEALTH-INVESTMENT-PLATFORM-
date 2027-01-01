/** Read-only sandbox: integrations are intentionally unavailable. */
export class ApiClientError extends Error {
    constructor(public statusCode: number, public error: { code: string; message: string }) {
        super(error.message);
    }
}
export async function calculateFee(_data: unknown): Promise<never> {
    throw new ApiClientError(403, { code: 'SANDBOX_ONLY', message: 'Fees and payments are unavailable in this sample.' });
}
export const apiClient = { calculateFee };
export default apiClient;
