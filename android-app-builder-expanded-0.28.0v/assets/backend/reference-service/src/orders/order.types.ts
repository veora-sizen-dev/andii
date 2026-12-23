export interface OrderItem {
  readonly sku: string;
  readonly quantity: number;
  readonly unitAmountCents: number;
}

export interface Order {
  readonly id: string;
  readonly tenantId: string;
  readonly ownerId: string;
  readonly status: 'pending' | 'paid' | 'cancelled';
  readonly currency: string;
  readonly items: readonly OrderItem[];
  readonly amountCents: number;
  readonly createdAt: string;
}

export interface CreateOrderDto {
  readonly currency?: string;
  readonly items?: Array<{ sku?: string; quantity?: number; unitAmountCents?: number }>;
}
