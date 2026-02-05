import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { map, Observable } from 'rxjs';

import { CartItem, Product } from '../models/models';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly baseUrl = 'http://127.0.0.1:8000';

  constructor(private readonly http: HttpClient) {}

  getProducts(): Observable<Product[]> {
    return this.http.get<Product[]>(`${this.baseUrl}/products`);
  }

  checkout(customerName: string, customerEmail: string, cartItems: CartItem[]): Observable<number> {
    return this.http
      .post<{ id: number }>(`${this.baseUrl}/orders`, {
        customer_name: customerName,
        customer_email: customerEmail,
        items: cartItems.map((item) => ({ product_id: item.product.id, quantity: item.quantity }))
      })
      .pipe(map((order) => order.id));
  }
}
