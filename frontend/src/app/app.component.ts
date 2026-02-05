import { CommonModule } from '@angular/common';
import { Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { CartItem, Product } from './models/models';
import { ApiService } from './services/api.service';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent implements OnInit {
  products: Product[] = [];
  cart: CartItem[] = [];
  customerName = '';
  customerEmail = '';
  orderMessage = '';

  constructor(private readonly apiService: ApiService) {}

  ngOnInit(): void {
    this.apiService.getProducts().subscribe((products) => {
      this.products = products;
    });
  }

  addToCart(product: Product): void {
    const existing = this.cart.find((item) => item.product.id === product.id);
    if (existing) {
      existing.quantity += 1;
      return;
    }
    this.cart.push({ product, quantity: 1 });
  }

  get cartTotal(): number {
    return this.cart.reduce((sum, item) => sum + item.product.price * item.quantity, 0);
  }

  checkout(): void {
    this.orderMessage = '';
    if (!this.customerName || !this.customerEmail || this.cart.length === 0) {
      this.orderMessage = 'Please fill name/email and add products to cart.';
      return;
    }

    this.apiService.checkout(this.customerName, this.customerEmail, this.cart).subscribe((orderId) => {
      this.orderMessage = `Order #${orderId} successfully placed.`;
      this.cart = [];
      this.customerName = '';
      this.customerEmail = '';
    });
  }
}
