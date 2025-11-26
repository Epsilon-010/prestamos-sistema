import { ComponentFixture, TestBed } from '@angular/core/testing';

import { CardObject } from './card-object';

describe('CardObject', () => {
  let component: CardObject;
  let fixture: ComponentFixture<CardObject>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [CardObject]
    })
    .compileComponents();

    fixture = TestBed.createComponent(CardObject);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
